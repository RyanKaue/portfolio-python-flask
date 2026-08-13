from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import Projeto, Mensagem
from app.forms import ContatoForm
from app.services.email_service import enviar_email_contato

main = Blueprint('main', __name__)

@main.route('/')
def home():
    projetos_destaque = Projeto.query.filter_by(destaque=True).order_by(Projeto.data_criacao.desc()).limit(3).all()
    total_projetos = Projeto.query.count()
    return render_template(
        'index.html', 
        projetos=projetos_destaque, 
        total_projetos=total_projetos
    )

@main.route('/projetos')
def projetos():
    tecnologia_filtro = request.args.get('tech')
    if tecnologia_filtro:
        todos_projetos = Projeto.query.filter(
            Projeto.tecnologias.ilike(f'%{tecnologia_filtro}%')
        ).order_by(Projeto.data_criacao.desc()).all()
    else:
        todos_projetos = Projeto.query.order_by(Projeto.data_criacao.desc()).all()
        
    # Coletar todas as tecnologias únicas para os filtros no frontend
    projetos_raw = Projeto.query.all()
    techs_set = set()
    for p in projetos_raw:
        for t in p.tech_list():
            techs_set.add(t)
    todas_techs = sorted(list(techs_set))

    return render_template(
        'projetos.html', 
        projetos=todos_projetos, 
        todas_techs=todas_techs,
        tech_selecionada=tecnologia_filtro
    )

@main.route('/projetos/<int:id>')
def projeto_detalhe(id):
    projeto = db.get_or_404(Projeto, id)
    projetos_relacionados = Projeto.query.filter(Projeto.id != id).limit(2).all()
    return render_template('projeto_detalhe.html', projeto=projeto, relacionados=projetos_relacionados)

@main.route('/sobre')
def sobre():
    return render_template('sobre.html')

@main.route('/contato', methods=['GET', 'POST'])
def contato():
    form = ContatoForm()
    if form.validate_on_submit():
        nova_mensagem = Mensagem(
            nome=form.nome.data,
            email=form.email.data,
            assunto=form.assunto.data,
            mensagem=form.mensagem.data
        )
        db.session.add(nova_mensagem)
        db.session.commit()
        
        # Tentar enviar e-mail de notificação
        enviar_email_contato(
            nome=form.nome.data,
            email=form.email.data,
            assunto=form.assunto.data,
            mensagem=form.mensagem.data
        )
        
        flash('Mensagem enviada com sucesso! Obrigado pelo contato.', 'success')
        return redirect(url_for('main.contato'))

    return render_template('contato.html', form=form)
