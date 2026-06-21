from datetime import datetime, timezone

from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.modelos import Coluna, Quadro
from app.repositorios import quadros as repositorio
from app.repositorios import cartoes as repositorio_cartoes
from app.servicos.acesso import ErroAcesso, obter_projeto_autorizado


COLUNAS_OBRIGATORIAS = (("A Fazer", 0), ("Fazendo", 1), ("Feito", 2))


class ErroQuadro(Exception):
    pass


def listar_quadros(usuario_id, projeto_id):
    projeto = obter_projeto_autorizado(usuario_id, projeto_id)
    return projeto, repositorio.listar_por_projeto(projeto.id)


def obter_quadro(usuario_id, quadro_id):
    quadro = repositorio.buscar_participante(usuario_id, quadro_id)
    if quadro is None:
        raise ErroAcesso("Quadro indisponivel.")
    return quadro


def consultar_quadro(usuario_id, quadro_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    colunas = []
    for coluna, quantidade in repositorio.listar_colunas_com_quantidade(quadro.id):
        colunas.append(
            {
                "registro": coluna,
                "quantidade": quantidade,
                "limite_atingido": (
                    coluna.limite_wip is not None and quantidade >= coluna.limite_wip
                ),
            }
        )
    cartoes = {}
    for cartao, responsavel in repositorio_cartoes.listar_por_quadro(quadro.id):
        cartoes.setdefault((cartao.raia_id, cartao.coluna_id), []).append(
            {"registro": cartao, "responsavel": responsavel}
        )
    return quadro, repositorio.listar_raias(quadro.id), colunas, cartoes


def criar_quadro(usuario_id, projeto_id, nome, descricao):
    projeto = obter_projeto_autorizado(usuario_id, projeto_id)
    nome, descricao, erros = _validar_dados(nome, descricao)
    if erros:
        return None, erros

    try:
        quadro = Quadro(projeto_id=projeto.id, nome=nome, descricao=descricao)
        repositorio.adicionar(quadro)
        db.session.flush()
        for nome_coluna, ordem in COLUNAS_OBRIGATORIAS:
            repositorio.adicionar(
                Coluna(quadro_id=quadro.id, nome=nome_coluna, ordem=ordem)
            )
        db.session.commit()
        return quadro, {}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroQuadro("Nao foi possivel criar o quadro.") from erro


def editar_quadro(usuario_id, quadro_id, nome, descricao):
    quadro = obter_quadro(usuario_id, quadro_id)
    nome, descricao, erros = _validar_dados(nome, descricao)
    if erros:
        return quadro, erros

    try:
        quadro.nome = nome
        quadro.descricao = descricao
        quadro.atualizado_em = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        db.session.commit()
        return quadro, {}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroQuadro("Nao foi possivel atualizar o quadro.") from erro


def excluir_quadro(usuario_id, quadro_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    projeto_id = quadro.projeto_id
    try:
        repositorio.excluir(quadro)
        db.session.commit()
        return projeto_id
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroQuadro("Nao foi possivel excluir o quadro.") from erro


def _validar_dados(nome, descricao):
    nome = nome.strip()
    descricao = descricao.strip() or None
    erros = {}
    if not nome:
        erros["nome"] = "Informe o nome do quadro."
    return nome, descricao, erros
