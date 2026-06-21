from sqlalchemy import func

from app.extensions import db
from app.modelos import Cartao, Coluna, Raia, Usuario, UsuarioProjeto


def listar_por_quadro(quadro_id):
    return (
        db.session.query(Cartao, Usuario)
        .join(Usuario, Usuario.id == Cartao.responsavel_id)
        .filter(Cartao.quadro_id == quadro_id)
        .order_by(Cartao.identificador, Cartao.id)
        .all()
    )


def buscar(quadro_id, cartao_id):
    return Cartao.query.filter_by(quadro_id=quadro_id, id=cartao_id).one_or_none()


def buscar_com_responsavel(quadro_id, cartao_id):
    return (
        db.session.query(Cartao, Usuario, Raia, Coluna)
        .join(Usuario, Usuario.id == Cartao.responsavel_id)
        .join(Raia, (Raia.quadro_id == Cartao.quadro_id) & (Raia.id == Cartao.raia_id))
        .join(
            Coluna,
            (Coluna.quadro_id == Cartao.quadro_id) & (Coluna.id == Cartao.coluna_id),
        )
        .filter(Cartao.quadro_id == quadro_id, Cartao.id == cartao_id)
        .one_or_none()
    )


def buscar_por_identificador(quadro_id, identificador):
    return Cartao.query.filter_by(
        quadro_id=quadro_id, identificador=identificador
    ).one_or_none()


def buscar_raia(quadro_id, raia_id):
    return Raia.query.filter_by(quadro_id=quadro_id, id=raia_id).one_or_none()


def buscar_coluna(quadro_id, coluna_id):
    return Coluna.query.filter_by(quadro_id=quadro_id, id=coluna_id).one_or_none()


def listar_raias(quadro_id):
    return Raia.query.filter_by(quadro_id=quadro_id).order_by(Raia.ordem).all()


def listar_colunas(quadro_id):
    return Coluna.query.filter_by(quadro_id=quadro_id).order_by(Coluna.ordem).all()


def contar_na_coluna(quadro_id, coluna_id):
    return (
        db.session.query(func.count(Cartao.id))
        .filter_by(quadro_id=quadro_id, coluna_id=coluna_id)
        .scalar()
    )


def listar_participantes(projeto_id):
    return (
        Usuario.query.join(UsuarioProjeto, UsuarioProjeto.usuario_id == Usuario.id)
        .filter(UsuarioProjeto.projeto_id == projeto_id)
        .order_by(Usuario.nome, Usuario.id)
        .all()
    )


def participante_do_projeto(projeto_id, usuario_id):
    return UsuarioProjeto.query.filter_by(
        projeto_id=projeto_id, usuario_id=usuario_id
    ).one_or_none()


def adicionar(registro):
    db.session.add(registro)


def excluir(registro):
    db.session.delete(registro)
