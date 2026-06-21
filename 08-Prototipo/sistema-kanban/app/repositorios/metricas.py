from sqlalchemy import func

from app.extensions import db
from app.modelos import Cartao, Coluna, HistoricoCartao


def listar_tempos_concluidos(quadro_id, inicio, fim_exclusivo):
    primeira_entrada_fazendo = (
        db.session.query(
            HistoricoCartao.cartao_id.label("cartao_id"),
            func.min(HistoricoCartao.ocorrido_em).label("entrada_fazendo"),
        )
        .join(
            Coluna,
            (Coluna.quadro_id == HistoricoCartao.quadro_id)
            & (Coluna.id == HistoricoCartao.coluna_destino_id),
        )
        .filter(
            HistoricoCartao.quadro_id == quadro_id,
            Coluna.nome == "Fazendo",
        )
        .group_by(HistoricoCartao.cartao_id)
        .subquery()
    )
    primeira_entrada_feito = (
        db.session.query(
            HistoricoCartao.cartao_id.label("cartao_id"),
            func.min(HistoricoCartao.ocorrido_em).label("entrada_feito"),
        )
        .join(
            Coluna,
            (Coluna.quadro_id == HistoricoCartao.quadro_id)
            & (Coluna.id == HistoricoCartao.coluna_destino_id),
        )
        .filter(
            HistoricoCartao.quadro_id == quadro_id,
            Coluna.nome == "Feito",
        )
        .group_by(HistoricoCartao.cartao_id)
        .subquery()
    )

    return (
        db.session.query(
            Cartao,
            primeira_entrada_fazendo.c.entrada_fazendo,
            primeira_entrada_feito.c.entrada_feito,
        )
        .join(
            primeira_entrada_feito,
            primeira_entrada_feito.c.cartao_id == Cartao.id,
        )
        .outerjoin(
            primeira_entrada_fazendo,
            primeira_entrada_fazendo.c.cartao_id == Cartao.id,
        )
        .filter(
            Cartao.quadro_id == quadro_id,
            primeira_entrada_feito.c.entrada_feito >= inicio,
            primeira_entrada_feito.c.entrada_feito < fim_exclusivo,
        )
        .order_by(primeira_entrada_feito.c.entrada_feito, Cartao.identificador)
        .all()
    )


def contar_wip(quadro_id):
    return (
        db.session.query(func.count(Cartao.id))
        .join(
            Coluna,
            (Coluna.quadro_id == Cartao.quadro_id)
            & (Coluna.id == Cartao.coluna_id),
        )
        .filter(Cartao.quadro_id == quadro_id, Coluna.nome == "Fazendo")
        .scalar()
    )
