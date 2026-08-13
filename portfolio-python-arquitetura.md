# Aplicação de Portfólio em Python — Processo, Linguagem e Arquitetura

## Sumário

1. [Visão Geral do Projeto](#visão-geral-do-projeto)
2. [Stack Tecnológica](#stack-tecnológica)
3. [Arquitetura da Aplicação](#arquitetura-da-aplicação)
4. [Estrutura de Pastas](#estrutura-de-pastas)
5. [Modelagem de Dados](#modelagem-de-dados)
6. [Processo de Desenvolvimento (Passo a Passo)](#processo-de-desenvolvimento-passo-a-passo)
7. [Rotas e Funcionalidades](#rotas-e-funcionalidades)
8. [Frontend (Templates e Estilo)](#frontend-templates-e-estilo)
9. [Formulário de Contato](#formulário-de-contato)
10. [Segurança](#segurança)
11. [Testes](#testes)
12. [Deploy (Colocar no Ar)](#deploy-colocar-no-ar)
13. [Checklist Final](#checklist-final)

---

## Visão Geral do Projeto

O objetivo é construir um **site de portfólio pessoal 100% funcional**, escrito em Python, que permita:

- Apresentar informações pessoais/profissionais (sobre mim, habilidades, formação).
- Exibir projetos (com imagem, descrição, link para repositório/demo).
- Ter uma página de contato funcional (envio de e-mail ou formulário salvo em banco).
- Ser responsivo (funcionar bem em celular e desktop).
- Ser fácil de manter e hospedar gratuitamente.

Esse tipo de aplicação é ideal para demonstrar habilidades técnicas, já que o próprio site já serve como prova de competência.

---

## Stack Tecnológica

| Camada | Tecnologia | Motivo da escolha |
|---|---|---|
| Linguagem | **Python 3.11+** | Requisito do projeto, moderna, com suporte de longo prazo |
| Framework Web | **Flask** | Leve, simples de entender, ótimo para portfólios (alternativa: Django, mais robusto, se quiser algo maior) |
| Templates | **Jinja2** (nativo do Flask) | Permite HTML dinâmico sem complicação |
| Estilo | **CSS puro ou Bootstrap 5** | Rápido de aplicar, responsivo por padrão |
| Banco de Dados | **SQLite** (via SQLAlchemy) | Não exige servidor externo, ótimo para projeto pequeno/médio |
| ORM | **Flask-SQLAlchemy** | Facilita manipulação do banco sem escrever SQL puro |
| Formulários | **Flask-WTF** | Validação de formulários e proteção CSRF |
| Envio de E-mail | **Flask-Mail** ou API externa (ex: SendGrid) | Para o formulário de contato funcionar de verdade |
| Variáveis de ambiente | **python-dotenv** | Mantém senhas e chaves fora do código |
| Deploy | **Render / Railway / PythonAnywhere** | Opções gratuitas e simples para Flask |
| Controle de versão | **Git + GitHub** | Versionamento e também prova social do portfólio |

> Alternativa mais simples (sem banco de dados): usar apenas Flask + arquivos HTML/Jinja2 com os dados dos projetos em um arquivo `data.py` ou `projetos.json`. Ótimo para quem quer algo rápido e 100% funcional sem complexidade de banco.

---

## Arquitetura da Aplicação

Modelo de arquitetura em camadas (MVC simplificado, comum em aplicações Flask):

```
┌─────────────────────────────┐
│         Cliente (navegador)  │
└──────────────┬───────────────┘
               │ HTTP
┌──────────────▼───────────────┐
│        Camada de Rotas       │  → app/routes.py
│   (Controllers / Views)      │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│      Camada de Serviços      │  → app/services/
│  (regras de negócio, envio   │
│   de e-mail, validações)     │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│      Camada de Modelos       │  → app/models.py
│   (SQLAlchemy / banco)       │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│         Banco de Dados       │  → SQLite (portfolio.db)
└───────────────────────────────┘
```

**Fluxo de uma requisição:**

1. Usuário acessa uma URL (ex: `/projetos`).
2. Flask direciona para a função de rota correspondente.
3. A rota busca dados (modelos ou arquivo estático) e escolhe o template.
4. O Jinja2 renderiza o HTML com os dados.
5. O HTML é devolvido ao navegador.

---

## Estrutura de Pastas

```
portfolio/
├── app/
│   ├── __init__.py          # cria e configura a aplicação Flask
│   ├── routes.py            # todas as rotas (home, projetos, contato)
│   ├── models.py            # modelos do banco (Projeto, Mensagem)
│   ├── forms.py             # formulários (Flask-WTF)
│   ├── services/
│   │   └── email_service.py # lógica de envio de e-mail
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   ├── js/
│   │   │   └── main.js
│   │   └── img/
│   │       └── projetos/
│   └── templates/
│       ├── base.html        # layout base (menu, rodapé)
│       ├── index.html       # página inicial / sobre mim
│       ├── projetos.html    # lista de projetos
│       ├── projeto_detalhe.html
│       └── contato.html
├── instance/
│   └── portfolio.db         # banco SQLite (gerado automaticamente)
├── tests/
│   └── test_routes.py
├── .env                      # variáveis sensíveis (não sobe pro Git)
├── .gitignore
├── requirements.txt
├── run.py                    # ponto de entrada da aplicação
└── README.md
```

---

## Modelagem de Dados

### Tabela `Projeto`

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer (PK) | Identificador único |
| titulo | String | Nome do projeto |
| descricao | Text | Descrição detalhada |
| imagem | String | Caminho da imagem de capa |
| tecnologias | String | Ex: "Python, Flask, SQLite" |
| link_repositorio | String | URL do GitHub |
| link_demo | String | URL da demo online (opcional) |
| destaque | Boolean | Se aparece na home |

### Tabela `Mensagem` (contato)

| Campo | Tipo | Descrição |
|---|---|---|
| id | Integer (PK) | Identificador único |
| nome | String | Nome de quem enviou |
| email | String | E-mail de contato |
| mensagem | Text | Conteúdo da mensagem |
| data_envio | DateTime | Data/hora do envio |

Exemplo em `models.py`:

```python
from datetime import datetime
from app import db

class Projeto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    imagem = db.Column(db.String(200))
    tecnologias = db.Column(db.String(200))
    link_repositorio = db.Column(db.String(200))
    link_demo = db.Column(db.String(200))
    destaque = db.Column(db.Boolean, default=False)

class Mensagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    data_envio = db.Column(db.DateTime, default=datetime.utcnow)
```

---

## Processo de Desenvolvimento (Passo a Passo)

### 1. Planejamento
- Definir seções do portfólio: Sobre mim, Projetos, Habilidades, Contato.
- Reunir conteúdo: textos, imagens, links de projetos reais.

### 2. Configuração do ambiente
```bash
mkdir portfolio && cd portfolio
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
pip install flask flask-sqlalchemy flask-wtf flask-mail python-dotenv
pip freeze > requirements.txt
```

### 3. Criar a fábrica de aplicação (`app/__init__.py`)
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

load_dotenv()
db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'chave-dev')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///portfolio.db'

    db.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()

    return app
```

### 4. Ponto de entrada (`run.py`)
```python
from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```

### 5. Criar as rotas (`app/routes.py`)
```python
from flask import Blueprint, render_template, redirect, url_for, flash
from app.models import Projeto, Mensagem
from app.forms import ContatoForm
from app import db

main = Blueprint('main', __name__)

@main.route('/')
def home():
    projetos_destaque = Projeto.query.filter_by(destaque=True).all()
    return render_template('index.html', projetos=projetos_destaque)

@main.route('/projetos')
def projetos():
    todos_projetos = Projeto.query.all()
    return render_template('projetos.html', projetos=todos_projetos)

@main.route('/projetos/<int:id>')
def projeto_detalhe(id):
    projeto = Projeto.query.get_or_404(id)
    return render_template('projeto_detalhe.html', projeto=projeto)

@main.route('/contato', methods=['GET', 'POST'])
def contato():
    form = ContatoForm()
    if form.validate_on_submit():
        nova_mensagem = Mensagem(
            nome=form.nome.data,
            email=form.email.data,
            mensagem=form.mensagem.data
        )
        db.session.add(nova_mensagem)
        db.session.commit()
        flash('Mensagem enviada com sucesso!', 'success')
        return redirect(url_for('main.contato'))
    return render_template('contato.html', form=form)
```

### 6. Criar templates HTML (ver seção Frontend abaixo)

### 7. Popular o banco com projetos iniciais (script `seed.py`)
```python
from app import create_app, db
from app.models import Projeto

app = create_app()

with app.app_context():
    db.session.add(Projeto(
        titulo="Sistema de Tarefas",
        descricao="App para gerenciar tarefas diárias com Flask e SQLite.",
        imagem="img/projetos/tarefas.png",
        tecnologias="Python, Flask, SQLite",
        link_repositorio="https://github.com/seu-usuario/tarefas",
        destaque=True
    ))
    db.session.commit()
    print("Banco populado com sucesso!")
```

### 8. Testar localmente
```bash
python run.py
# acessar http://127.0.0.1:5000
```

### 9. Versionar com Git
```bash
git init
echo "venv/\n.env\ninstance/\n__pycache__/" > .gitignore
git add .
git commit -m "Estrutura inicial do portfólio"
git remote add origin https://github.com/seu-usuario/portfolio.git
git push -u origin main
```

### 10. Deploy (ver seção específica)

---

## Rotas e Funcionalidades

| Rota | Método | Função |
|---|---|---|
| `/` | GET | Página inicial com resumo e projetos em destaque |
| `/projetos` | GET | Lista todos os projetos |
| `/projetos/<id>` | GET | Detalhe de um projeto específico |
| `/contato` | GET, POST | Formulário de contato |
| `/sobre` | GET | Página "sobre mim" (opcional, pode ser parte da home) |

---

## Frontend (Templates e Estilo)

`app/templates/base.html`:
```html
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Meu Portfólio{% endblock %}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <nav>
        <a href="{{ url_for('main.home') }}">Início</a>
        <a href="{{ url_for('main.projetos') }}">Projetos</a>
        <a href="{{ url_for('main.contato') }}">Contato</a>
    </nav>

    <main>
        {% with messages = get_flashed_messages(with_categories=true) %}
            {% for category, message in messages %}
                <div class="alert {{ category }}">{{ message }}</div>
            {% endfor %}
        {% endwith %}

        {% block content %}{% endblock %}
    </main>

    <footer>
        <p>&copy; 2026 Seu Nome. Todos os direitos reservados.</p>
    </footer>
</body>
</html>
```

Recomendação de estilo: usar **CSS com variáveis** (`:root { --cor-primaria: ... }`), tipografia legível (ex: Inter, Poppins), grid responsivo com `display: grid` ou Flexbox, e mobile-first.

---

## Formulário de Contato

`app/forms.py`:
```python
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class ContatoForm(FlaskForm):
    nome = StringField('Nome', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('E-mail', validators=[DataRequired(), Email()])
    mensagem = TextAreaField('Mensagem', validators=[DataRequired(), Length(min=10)])
    submit = SubmitField('Enviar')
```

Para enviar de fato um e-mail (além de salvar no banco), use **Flask-Mail** com uma conta de e-mail (ex: Gmail com senha de app) ou um serviço como SendGrid/Resend — mais confiável para produção.

---

## Segurança

- Nunca deixar `SECRET_KEY`, senhas ou chaves de API no código: usar `.env` + `python-dotenv`.
- Ativar proteção **CSRF** (já incluída no Flask-WTF).
- Validar e sanitizar todos os campos de formulário.
- Usar HTTPS em produção (a maioria dos serviços de deploy já fornece isso automaticamente).
- Definir `debug=False` em produção.
- Adicionar limite de requisições (rate limiting) na rota de contato para evitar spam, se necessário (ex: `Flask-Limiter`).

---

## Testes

`tests/test_routes.py`:
```python
import pytest
from app import create_app, db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client

def test_home_status_code(client):
    response = client.get('/')
    assert response.status_code == 200

def test_contato_status_code(client):
    response = client.get('/contato')
    assert response.status_code == 200
```

Executar com:
```bash
pip install pytest
pytest
```

---

## Deploy (Colocar no Ar)

### Opção 1 — Render (recomendada, gratuita e simples)
1. Subir o código no GitHub.
2. Criar conta em render.com e conectar o repositório.
3. Definir comando de build: `pip install -r requirements.txt`
4. Definir comando de start: `gunicorn run:app`
5. Adicionar `gunicorn` no `requirements.txt`.
6. Configurar variáveis de ambiente (SECRET_KEY etc.) no painel do Render.

### Opção 2 — PythonAnywhere
- Ideal para quem quer algo mais simples, com upload direto de arquivos e configuração via painel web.

### Opção 3 — Railway
- Similar ao Render, com deploy automático a cada push no GitHub.

---

## Checklist Final

- [ ] Ambiente virtual configurado e `requirements.txt` atualizado
- [ ] Estrutura de pastas organizada (rotas, modelos, templates, static)
- [ ] Banco de dados criado e populado com projetos reais
- [ ] Formulário de contato validando e salvando/enviando mensagens
- [ ] Layout responsivo testado em celular e desktop
- [ ] `.env` fora do controle de versão (`.gitignore`)
- [ ] Testes básicos passando
- [ ] Aplicação publicada com link funcionando (HTTPS)
- [ ] README.md do repositório explicando como rodar o projeto localmente
- [ ] Link do portfólio incluído no próprio portfólio (LinkedIn, GitHub, e-mail)

---

## Considerações Finais

Essa arquitetura equilibra simplicidade e boas práticas: é enxuta o suficiente para ser construída em poucos dias, mas segue padrões (separação de camadas, ORM, formulários validados, variáveis de ambiente) que qualquer recrutador técnico reconhece como maduros. Se o objetivo for aprender mais sobre APIs, o próximo passo natural é separar backend (Flask como API REST) e frontend (React ou HTML/JS puro consumindo a API) — mas para um portfólio funcional e direto, o modelo Flask + Jinja2 + SQLite descrito aqui já entrega um resultado completo, hospedável e fácil de manter.
