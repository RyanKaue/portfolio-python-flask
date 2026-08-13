# Aplicação de Portfólio em Python — Flask & Arquitetura de Software

Aplicação web profissional de portfólio pessoal 100% funcional construída em Python com o micro-framework **Flask**, persitência de dados via **SQLAlchemy (SQLite)**, formulários validados com **Flask-WTF**, arquitetura em camadas (MVC), estilo responsivo e suíte de testes com **pytest**.

---

## 🚀 Tecnologias Utilizadas

| Camada | Tecnologia |
|---|---|
| **Linguagem** | Python 3.11+ |
| **Framework Web** | Flask |
| **Templates** | Jinja2 (HTML5 semântico) |
| **Estilização** | CSS3 Moderno (Design System com Variáveis CSS & Glassmorphism) |
| **Banco de Dados** | SQLite |
| **ORM** | Flask-SQLAlchemy |
| **Formulários & CSRF** | Flask-WTF / Email-Validator |
| **Testes** | pytest |
| **Servidor de Produção** | Gunicorn |

---

## 📁 Estrutura de Pastas

```
projeto/
├── app/
│   ├── __init__.py          # Fábrica da aplicação (create_app) e configurações
│   ├── routes.py            # Rotas e controladores (Blueprint 'main')
│   ├── models.py            # Modelos do banco de dados (Projeto, Mensagem)
│   ├── forms.py             # Formulários e validadores Flask-WTF
│   ├── services/
│   │   └── email_service.py # Serviço desacoplado para envio de e-mails
│   ├── static/
│   │   ├── css/style.css    # Estilização responsiva moderna com tema escuro
│   │   └── js/main.js       # Micro-interações e menu mobile
│   └── templates/
│       ├── base.html        # Layout mestre com navegação e footer
│       ├── index.html       # Página inicial (Sobre mim & Destaques)
│       ├── projetos.html    # Catálogo completo com filtro por tecnologia
│       ├── projeto_detalhe.html # Detalhes de um projeto individual
│       ├── sobre.html       # Trajetória e diferenciais técnicos
│       ├── contato.html     # Formulário de contato validado
│       ├── 404.html         # Página de erro 404 personalizada
│       └── 500.html         # Página de erro 500 personalizada
├── instance/
│   └── portfolio.db         # Banco de dados SQLite gerado automaticamente
├── tests/
│   └── test_routes.py       # Suíte de testes automatizados com pytest
├── .env                     # Variáveis de ambiente
├── .gitignore               # Arquivos ignorados no controle de versão
├── requirements.txt         # Dependências do projeto
├── run.py                   # Ponto de entrada da aplicação
├── seed.py                  # Script para popular o banco com projetos de exemplo
└── README.md                # Documentação do projeto
```

---

## ⚙️ Como Executar o Projeto Localmente

### 1. Pré-requisitos
Certifique-se de ter o **Python 3.11+** instalado em sua máquina.

### 2. Criar e Ativar o Ambiente Virtual
No terminal, na pasta raiz do projeto:

**No Windows (PowerShell / Command Prompt):**
```powershell
python -m venv venv
.\venv\Scripts\activate
```

**No Linux / Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as Dependências
```bash
pip install -r requirements.txt
```

### 4. Popular o Banco de Dados (Seed Inicial)
Execute o script de seed para criar as tabelas e popular o banco com projetos demonstrativos:
```bash
python seed.py
```

### 5. Iniciar o Servidor de Desenvolvimento
```bash
python run.py
```
Acesse a aplicação no navegador em: **`http://127.0.0.1:5000`**

---

## 🧪 Executando os Testes Automatizados

Para rodar a suíte de testes de rotas, formulários e persistência de dados:
```bash
pytest
```

---

## 🌐 Deploy em Produção (Render / Railway)

### Deploy no Render:
1. Suba o código para o seu repositório no **GitHub**.
2. No painel do Render (render.com), crie um novo **Web Service**.
3. Conecte ao seu repositório.
4. Defina o **Build Command**:
   ```bash
   pip install -r requirements.txt && python seed.py
   ```
5. Defina o **Start Command**:
   ```bash
   gunicorn run:app
   ```
6. Adicione as variáveis de ambiente necessárias (`SECRET_KEY`, etc.) nas configurações da aplicação.

---

## 🔒 Segurança & Boas Práticas
- Proteção nativa contra **CSRF** em formulários.
- Sanitização de inputs do usuário.
- Chaves secretas gerenciadas via `.env`.
- Tratamento de exceções e erros HTTP (404/500).
