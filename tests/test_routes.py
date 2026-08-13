import pytest
from app import create_app, db
from app.models import Projeto, Mensagem

@pytest.fixture
def client():
    # Cria a aplicação configurada para ambiente de testes com banco SQLite em memória
    app = create_app({
        'TESTING': True,
        'WTF_CSRF_ENABLED': False,  # Desativa CSRF para facilitar testes de POST nos formulários
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:'
    })

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            
            # Adiciona dados de teste
            p1 = Projeto(
                titulo="Projeto Teste 1",
                resumo="Resumo teste 1",
                descricao="Descrição longa do projeto de teste 1",
                tecnologias="Python, Flask",
                destaque=True
            )
            db.session.add(p1)
            db.session.commit()

        yield client

def test_home_status_code(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"DevPortfolio" in response.data
    assert b"Projeto Teste 1" in response.data

def test_projetos_status_code(client):
    response = client.get('/projetos')
    assert response.status_code == 200
    assert b"Projeto Teste 1" in response.data

def test_projeto_detalhe_sucesso(client):
    response = client.get('/projetos/1')
    assert response.status_code == 200
    assert b"Projeto Teste 1" in response.data
    assert b"Python" in response.data
    assert b"Flask" in response.data

def test_projeto_detalhe_nao_encontrado(client):
    response = client.get('/projetos/999')
    assert response.status_code == 404
    assert b"P\xc3\xa1gina n\xc3\xa3o encontrada" in response.data or b"404" in response.data

def test_sobre_status_code(client):
    response = client.get('/sobre')
    assert response.status_code == 200
    assert b"Sobre Mim" in response.data

def test_contato_get_status_code(client):
    response = client.get('/contato')
    assert response.status_code == 200
    assert b"Formul\xc3\xa1rio de Mensagem" in response.data or b"Contato" in response.data

def test_contato_post_envio_mensagem(client):
    response = client.post('/contato', data={
        'nome': 'Carlos Silva',
        'email': 'carlos@exemplo.com',
        'assunto': 'Proposta de Projeto',
        'mensagem': 'Olá, gostaria de solicitar um orçamento para um projeto Flask.'
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Mensagem enviada com sucesso" in response.data

    # Verifica se a mensagem foi persistida no banco em memória
    with client.application.app_context():
        msg = Mensagem.query.filter_by(email='carlos@exemplo.com').first()
        assert msg is not None
        assert msg.nome == 'Carlos Silva'
        assert msg.mensagem == 'Olá, gostaria de solicitar um orçamento para um projeto Flask.'
