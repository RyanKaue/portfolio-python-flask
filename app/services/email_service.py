import os
import logging

logger = logging.getLogger(__name__)

def enviar_email_contato(nome, email, assunto, mensagem):
    """
    Serviço desacoplado para envio de e-mails de notificação.
    Em ambiente de desenvolvimento sem servidor SMTP configurado,
    registra o log detalhado no console.
    """
    mail_server = os.getenv('MAIL_SERVER')
    mail_port = os.getenv('MAIL_PORT')
    mail_username = os.getenv('MAIL_USERNAME')
    mail_password = os.getenv('MAIL_PASSWORD')
    
    if mail_server and mail_username and mail_password:
        try:
            import smtplib
            from email.mime.text import MIMEText
            from email.mime.multipart import MIMEMultipart

            msg = MIMEMultipart()
            msg['From'] = mail_username
            msg['To'] = os.getenv('MAIL_DEFAULT_SENDER', mail_username)
            msg['Subject'] = f"[Contato Portfólio] {assunto or 'Nova Mensagem'}"

            corpo = f"Nova mensagem recebida no Portfólio:\n\nNome: {nome}\nE-mail: {email}\nAssunto: {assunto}\n\nMensagem:\n{mensagem}"
            msg.attach(MIMEText(corpo, 'plain', 'utf-8'))

            port = int(mail_port) if mail_port else 587
            server = smtplib.SMTP(mail_server, port)
            server.starttls()
            server.login(mail_username, mail_password)
            server.send_message(msg)
            server.quit()
            logger.info(f"E-mail de contato enviado com sucesso de {email}")
            return True
        except Exception as e:
            logger.error(f"Falha ao enviar e-mail via SMTP: {e}")
            return False
    else:
        logger.info(f"[DEV MODE - E-mail Simulad] De: {nome} <{email}> | Assunto: {assunto} | Mensagem: {mensagem}")
        return True
