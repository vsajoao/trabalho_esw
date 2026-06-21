from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.modelos import Raia
from app.repositorios import quadros as repositorio
from app.servicos.quadros import obter_quadro


class ErroConfiguracaoQuadro(Exception):
    pass


def consultar_configuracao(usuario_id, quadro_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    return quadro, repositorio.listar_raias(quadro.id), repositorio.listar_colunas(quadro.id)


def obter_raia(usuario_id, quadro_id, raia_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    raia = repositorio.buscar_raia(quadro.id, raia_id)
    if raia is None:
        raise ErroConfiguracaoQuadro("Raia indisponivel.")
    return quadro, raia


def criar_raia(usuario_id, quadro_id, nome):
    quadro = obter_quadro(usuario_id, quadro_id)
    nome, erros = _validar_nome(nome)
    if erros:
        return None, erros

    try:
        raia = Raia(
            quadro_id=quadro.id,
            nome=nome,
            ordem=repositorio.proxima_ordem_raia(quadro.id),
        )
        repositorio.adicionar(raia)
        db.session.commit()
        return raia, {}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroConfiguracaoQuadro("Nao foi possivel criar a raia.") from erro


def editar_raia(usuario_id, quadro_id, raia_id, nome):
    _, raia = obter_raia(usuario_id, quadro_id, raia_id)
    nome, erros = _validar_nome(nome)
    if erros:
        return raia, erros

    try:
        raia.nome = nome
        db.session.commit()
        return raia, {}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroConfiguracaoQuadro("Nao foi possivel atualizar a raia.") from erro


def excluir_raia(usuario_id, quadro_id, raia_id):
    quadro, raia = obter_raia(usuario_id, quadro_id, raia_id)
    if repositorio.raia_possui_referencias(raia.id):
        raise ErroConfiguracaoQuadro(
            "A raia nao pode ser excluida porque possui cartao ou historico vinculado."
        )

    ordem_excluida = raia.ordem
    try:
        repositorio.excluir(raia)
        db.session.flush()
        for outra_raia in repositorio.listar_raias(quadro.id):
            if outra_raia.ordem > ordem_excluida:
                outra_raia.ordem -= 1
        db.session.commit()
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroConfiguracaoQuadro("Nao foi possivel excluir a raia.") from erro


def definir_limites_wip(usuario_id, quadro_id, valores):
    quadro = obter_quadro(usuario_id, quadro_id)
    colunas = repositorio.listar_colunas(quadro.id)
    limites = {}
    erros = {}

    for coluna in colunas:
        campo = f"limite_{coluna.id}"
        valor = valores.get(campo, "").strip()
        if valor == "":
            limites[coluna.id] = None
            continue
        try:
            limite = int(valor)
        except ValueError:
            erros[campo] = "Informe um numero inteiro maior ou igual a zero."
            continue
        if limite < 0:
            erros[campo] = "Informe um numero inteiro maior ou igual a zero."
            continue
        limites[coluna.id] = limite

    if erros:
        return colunas, erros

    try:
        for coluna in colunas:
            coluna.limite_wip = limites[coluna.id]
        db.session.commit()
        return colunas, {}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroConfiguracaoQuadro("Nao foi possivel atualizar os limites WIP.") from erro


def _validar_nome(nome):
    nome = nome.strip()
    erros = {}
    if not nome:
        erros["nome"] = "Informe o nome da raia."
    return nome, erros
