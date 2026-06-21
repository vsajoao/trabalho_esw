from app.extensions import db
from app.modelos import Projeto, Quadro, Usuario, UsuarioProjeto


def buscar_usuario_por_email(email):
    return Usuario.query.filter_by(email=email).one_or_none()


def buscar_projeto_por_nome(nome):
    return Projeto.query.filter_by(nome=nome).one_or_none()


def listar_projetos_por_nome(nome):
    return Projeto.query.filter_by(nome=nome).order_by(Projeto.id).all()


def listar_quadros_por_nome(projeto_id, nome):
    return (
        Quadro.query.filter_by(projeto_id=projeto_id, nome=nome)
        .order_by(Quadro.id)
        .all()
    )


def buscar_participacao(usuario_id, projeto_id):
    return db.session.get(UsuarioProjeto, (usuario_id, projeto_id))


def adicionar(registro):
    db.session.add(registro)


def excluir(registro):
    db.session.delete(registro)
