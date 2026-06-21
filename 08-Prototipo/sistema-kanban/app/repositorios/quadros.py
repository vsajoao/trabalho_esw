from app.extensions import db
from sqlalchemy import func

from app.modelos import Cartao, Coluna, HistoricoCartao, Quadro, Raia, UsuarioProjeto


def listar_por_projeto(projeto_id):
    return (
        Quadro.query.filter_by(projeto_id=projeto_id)
        .order_by(Quadro.nome, Quadro.id)
        .all()
    )


def buscar_participante(usuario_id, quadro_id):
    return (
        Quadro.query.join(
            UsuarioProjeto,
            UsuarioProjeto.projeto_id == Quadro.projeto_id,
        )
        .filter(
            UsuarioProjeto.usuario_id == usuario_id,
            Quadro.id == quadro_id,
        )
        .one_or_none()
    )


def listar_colunas(quadro_id):
    return Coluna.query.filter_by(quadro_id=quadro_id).order_by(Coluna.ordem).all()


def listar_colunas_com_quantidade(quadro_id):
    return (
        db.session.query(Coluna, func.count(Cartao.id))
        .outerjoin(
            Cartao,
            (Cartao.quadro_id == Coluna.quadro_id)
            & (Cartao.coluna_id == Coluna.id),
        )
        .filter(Coluna.quadro_id == quadro_id)
        .group_by(Coluna.id)
        .order_by(Coluna.ordem)
        .all()
    )


def listar_raias(quadro_id):
    return Raia.query.filter_by(quadro_id=quadro_id).order_by(Raia.ordem).all()


def buscar_raia(quadro_id, raia_id):
    return Raia.query.filter_by(quadro_id=quadro_id, id=raia_id).one_or_none()


def proxima_ordem_raia(quadro_id):
    maior_ordem = (
        db.session.query(func.max(Raia.ordem))
        .filter_by(quadro_id=quadro_id)
        .scalar()
    )
    return 0 if maior_ordem is None else maior_ordem + 1


def raia_possui_referencias(raia_id):
    possui_cartao = db.session.query(Cartao.id).filter_by(raia_id=raia_id).first()
    possui_historico = (
        db.session.query(HistoricoCartao.id)
        .filter(
            (HistoricoCartao.raia_origem_id == raia_id)
            | (HistoricoCartao.raia_destino_id == raia_id)
        )
        .first()
    )
    return possui_cartao is not None or possui_historico is not None


def adicionar(registro):
    db.session.add(registro)


def excluir(registro):
    db.session.delete(registro)
