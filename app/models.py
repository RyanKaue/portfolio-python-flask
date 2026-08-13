from datetime import datetime
from app import db

class Projeto(db.Model):
    __tablename__ = 'projetos'

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    resumo = db.Column(db.String(255), nullable=True)
    descricao = db.Column(db.Text, nullable=False)
    imagem = db.Column(db.String(250), nullable=True)
    tecnologias = db.Column(db.String(250), nullable=True)
    link_repositorio = db.Column(db.String(250), nullable=True)
    link_demo = db.Column(db.String(250), nullable=True)
    destaque = db.Column(db.Boolean, default=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Projeto {self.titulo}>'

    def tech_list(self):
        if self.tecnologias:
            return [tech.strip() for tech in self.tecnologias.split(',')]
        return []


class Mensagem(db.Model):
    __tablename__ = 'mensagens'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    assunto = db.Column(db.String(200), nullable=True, default="Contato do Portfólio")
    mensagem = db.Column(db.Text, nullable=False)
    data_envio = db.Column(db.DateTime, default=datetime.utcnow)
    lida = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Mensagem de {self.nome} - {self.email}>'
