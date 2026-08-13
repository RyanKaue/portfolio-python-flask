from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class ContatoForm(FlaskForm):
    nome = StringField(
        'Nome', 
        validators=[
            DataRequired(message="O nome é obrigatório."), 
            Length(min=2, max=100, message="O nome deve ter entre 2 e 100 caracteres.")
        ],
        render_kw={"placeholder": "Seu nome completo"}
    )
    email = StringField(
        'E-mail', 
        validators=[
            DataRequired(message="O e-mail é obrigatório."), 
            Email(message="Por favor, insira um e-mail válido.")
        ],
        render_kw={"placeholder": "seu.email@exemplo.com"}
    )
    assunto = StringField(
        'Assunto',
        validators=[
            Length(max=200, message="O assunto pode ter no máximo 200 caracteres.")
        ],
        render_kw={"placeholder": "Assunto da mensagem (opcional)"}
    )
    mensagem = TextAreaField(
        'Mensagem', 
        validators=[
            DataRequired(message="A mensagem é obrigatória."), 
            Length(min=10, max=2000, message="A mensagem deve ter pelo menos 10 caracteres.")
        ],
        render_kw={"placeholder": "Escreva sua mensagem aqui...", "rows": 5}
    )
    submit = SubmitField('Enviar Mensagem')
