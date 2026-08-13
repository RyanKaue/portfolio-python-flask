from app import create_app, db
from app.models import Projeto, Mensagem

app = create_app()

def seed_database():
    with app.app_context():
        # Limpar registros existentes em modo de re-seeding
        db.drop_all()
        db.create_all()

        projetos_iniciais = [
            Projeto(
                titulo="Sistema de Autenticação MFA & Gestão de Identidades",
                resumo="Arquitetura resiliente de autenticação multifator (MFA) com suporte a TOTP, OAuth2 e JWT em Python Flask.",
                descricao="""Este projeto implementa uma solução corporativa de autenticação e autorização segura.
                
                Destaques do projeto:
                - Suporte a TOTP (Google Authenticator / Authy) com PyOTP.
                - Tokens JWT com controle de expiração e revogação.
                - Proteção contra ataques de Força Bruta com Rate Limiting.
                - Criptografia de senhas utilizando Argon2id e Bcrypt.
                - Suíte de testes automatizados com cobertura de 95%.""",
                imagem="",
                tecnologias="Python, Flask, SQLAlchemy, JWT, PyOTP, Security",
                link_repositorio="https://github.com/seu-usuario/mfa-auth-system",
                link_demo="",
                destaque=True
            ),
            Projeto(
                titulo="API REST de Gestão Financeira & Relatórios",
                resumo="Microserviço em Python para controle financeiro pessoal e empresarial com geração de gráficos e relatórios PDF.",
                descricao="""API de alta performance desenvolvida para processar grandes volumes de transações financeiras.
                
                Funcionalidades principais:
                - Endpoints RESTful completos para categorias, receitas e despesas.
                - Agendamento de relatórios periódicos em segundo plano com Celery e Redis.
                - Exportação de relatórios resumidos em formato PDF e Excel.
                - Modelagem eficiente com SQLAlchemy e PostgreSQL.""",
                imagem="",
                tecnologias="Python, Flask, SQLAlchemy, Celery, PostgreSQL, REST API",
                link_repositorio="https://github.com/seu-usuario/finance-api",
                link_demo="https://finance-demo.render.com",
                destaque=True
            ),
            Projeto(
                titulo="Gerenciador de Tarefas & Produtividade (TaskFlow)",
                resumo="Aplicação web interativa para organização de projetos e quadros Kanban com atualizações dinâmicas.",
                descricao="""Plataforma web no estilo Kanban criada para otimizar o fluxo de trabalho de equipes ágeis.
                
                Recursos:
                - Criação, edição e movimentação visual de cartões de tarefas.
                - Notificações em tempo real por e-mail sobre alterações de status.
                - Filtros por prioridade, responsável e prazo final.
                - Interface responsiva moderna desenvolvida com HTML5, CSS3 puro e JavaScript ES6.""",
                imagem="",
                tecnologias="Python, Flask, SQLite, Jinja2, JavaScript, CSS3",
                link_repositorio="https://github.com/seu-usuario/taskflow",
                link_demo="https://taskflow-demo.render.com",
                destaque=True
            ),
            Projeto(
                titulo="Monitor de Uptime & Health Check de Serviços",
                resumo="Ferramenta em Python para monitoramento continuo de disponibilidade de APIs e sites com envio de alertas via Telegram.",
                descricao="""Script e dashboard de monitoramento de disponibilidade de serviços online.
                
                Especificações:
                - Envio regular de requisições HTTP ping/healthcheck.
                - Medição de tempo de resposta e latência de rede.
                - Notificação instantânea via Webhook do Telegram/Discord em caso de instabilidade.
                - Histórico visual de uptime dos últimos 90 dias.""",
                imagem="",
                tecnologias="Python, Requests, Flask, SQLite, Telegram Webhook",
                link_repositorio="https://github.com/seu-usuario/uptime-monitor",
                link_demo="",
                destaque=False
            )
        ]

        db.session.add_all(projetos_iniciais)
        
        # Mensagem de teste inicial
        mensagem_teste = Mensagem(
            nome="Recrutador Tech",
            email="recrutador@techcompany.com",
            assunto="Oportunidade de Desenvolvedor Python",
            mensagem="Olá! Gostei muito do seu portfólio e da arquitetura do código. Gostaria de agendar uma conversa sobre uma vaga."
        )
        db.session.add(mensagem_teste)

        db.session.commit()
        print("[OK] Banco de dados populado com sucesso com 4 projetos e 1 mensagem inicial!")

if __name__ == '__main__':
    seed_database()
