from app.extensions import db
from app.modelos import Projeto, Usuario, UsuarioProjeto


def buscar_usuario_por_email(email):
    return Usuario.query.filter_by(email=email).one_or_none()


def listar_projetos_do_usuario(usuario_id):
    return (
        Projeto.query.join(
            UsuarioProjeto,
            UsuarioProjeto.projeto_id == Projeto.id,
        )
        .filter(UsuarioProjeto.usuario_id == usuario_id)
        .order_by(Projeto.nome, Projeto.id)
        .all()
    )


def buscar_projeto_participante(usuario_id, projeto_id):
    return (
        Projeto.query.join(
            UsuarioProjeto,
            UsuarioProjeto.projeto_id == Projeto.id,
        )
        .filter(
            UsuarioProjeto.usuario_id == usuario_id,
            Projeto.id == projeto_id,
        )
        .one_or_none()
    )


def adicionar(registro):
    db.session.add(registro)
