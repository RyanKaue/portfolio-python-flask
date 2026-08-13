import os
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()
db = SQLAlchemy()

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    
    # Configurações padrão
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'chave-secreta-dev-portfolio')
    
    # Assegura que o diretório da instância existe
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
        
    db_path = os.path.join(app.instance_path, 'portfolio.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_server_error(e):
        return render_template('500.html'), 500

    with app.app_context():
        db.create_all()

    return app
