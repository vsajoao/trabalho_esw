from datetime import date, datetime, timezone

from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.extensions import db
from app.modelos import Cartao, HistoricoCartao
from app.repositorios import cartoes as repositorio
from app.servicos.quadros import obter_quadro


PRIORIDADES = ("baixa", "media", "alta")


class ErroCartao(Exception):
    pass


def preparar_novo_cartao(usuario_id, quadro_id, raia_id, coluna_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    raia = repositorio.buscar_raia(quadro.id, raia_id)
    coluna = repositorio.buscar_coluna(quadro.id, coluna_id)
    if raia is None or coluna is None:
        raise ErroCartao("Posicao inicial indisponivel.")
    participantes = repositorio.listar_participantes(quadro.projeto_id)
    return quadro, raia, coluna, participantes


def obter_cartao(usuario_id, quadro_id, cartao_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    resultado = repositorio.buscar_com_responsavel(quadro.id, cartao_id)
    if resultado is None:
        raise ErroCartao("Cartao indisponivel.")
    return quadro, resultado


def preparar_edicao_cartao(usuario_id, quadro_id, cartao_id):
    quadro, resultado = obter_cartao(usuario_id, quadro_id, cartao_id)
    return quadro, resultado, repositorio.listar_participantes(quadro.projeto_id)


def preparar_movimentacao_cartao(usuario_id, quadro_id, cartao_id):
    quadro, resultado = obter_cartao(usuario_id, quadro_id, cartao_id)
    return (
        quadro,
        resultado,
        repositorio.listar_raias(quadro.id),
        repositorio.listar_colunas(quadro.id),
    )


def criar_cartao(usuario_id, quadro_id, raia_id, coluna_id, dados):
    quadro, raia, coluna, _ = preparar_novo_cartao(
        usuario_id, quadro_id, raia_id, coluna_id
    )
    valores, erros = _validar_dados(quadro, dados)
    if repositorio.buscar_por_identificador(quadro.id, valores["identificador"]):
        erros["identificador"] = "Ja existe um cartao com este identificador no quadro."
    if erros:
        return None, erros

    try:
        cartao = Cartao(
            quadro_id=quadro.id,
            raia_id=raia.id,
            coluna_id=coluna.id,
            **valores,
        )
        repositorio.adicionar(cartao)
        db.session.flush()
        repositorio.adicionar(
            HistoricoCartao(
                quadro_id=quadro.id,
                cartao_id=cartao.id,
                tipo_evento="criacao",
                raia_origem_id=None,
                coluna_origem_id=None,
                raia_destino_id=raia.id,
                coluna_destino_id=coluna.id,
                usuario_id=usuario_id,
            )
        )
        db.session.commit()
        return cartao, {}
    except IntegrityError as erro:
        db.session.rollback()
        if repositorio.buscar_por_identificador(quadro.id, valores["identificador"]):
            return None, {
                "identificador": "Ja existe um cartao com este identificador no quadro."
            }
        raise ErroCartao("Nao foi possivel criar o cartao.") from erro
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroCartao("Nao foi possivel criar o cartao.") from erro


def editar_cartao(usuario_id, quadro_id, cartao_id, dados):
    quadro = obter_quadro(usuario_id, quadro_id)
    cartao = repositorio.buscar(quadro.id, cartao_id)
    if cartao is None:
        raise ErroCartao("Cartao indisponivel.")

    valores, erros = _validar_dados(quadro, dados)
    duplicado = repositorio.buscar_por_identificador(
        quadro.id, valores["identificador"]
    )
    if duplicado is not None and duplicado.id != cartao.id:
        erros["identificador"] = "Ja existe um cartao com este identificador no quadro."
    if erros:
        return cartao, erros

    try:
        for campo, valor in valores.items():
            setattr(cartao, campo, valor)
        cartao.atualizado_em = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        db.session.commit()
        return cartao, {}
    except IntegrityError as erro:
        db.session.rollback()
        return cartao, {
            "identificador": "Ja existe um cartao com este identificador no quadro."
        }
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroCartao("Nao foi possivel atualizar o cartao.") from erro


def excluir_cartao(usuario_id, quadro_id, cartao_id):
    quadro = obter_quadro(usuario_id, quadro_id)
    cartao = repositorio.buscar(quadro.id, cartao_id)
    if cartao is None:
        raise ErroCartao("Cartao indisponivel.")
    try:
        repositorio.excluir(cartao)
        db.session.commit()
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroCartao("Nao foi possivel excluir o cartao.") from erro


def mover_cartao(usuario_id, quadro_id, cartao_id, dados):
    quadro = obter_quadro(usuario_id, quadro_id)
    cartao = repositorio.buscar(quadro.id, cartao_id)
    if cartao is None:
        raise ErroCartao("Cartao indisponivel.")

    raia_id = _identificador_inteiro(dados.get("raia_id"))
    coluna_id = _identificador_inteiro(dados.get("coluna_id"))
    raia = repositorio.buscar_raia(quadro.id, raia_id)
    coluna = repositorio.buscar_coluna(quadro.id, coluna_id)
    erros = {}
    if raia is None:
        erros["raia_id"] = "Selecione uma raia do quadro."
    if coluna is None:
        erros["coluna_id"] = "Selecione uma coluna do quadro."
    if not erros and cartao.raia_id == raia.id and cartao.coluna_id == coluna.id:
        erros["destino"] = "Selecione uma coluna ou raia diferente da posicao atual."
    if erros:
        return cartao, erros, None

    raia_origem_id = cartao.raia_id
    coluna_origem_id = cartao.coluna_id
    try:
        cartao.raia_id = raia.id
        cartao.coluna_id = coluna.id
        cartao.atualizado_em = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        repositorio.adicionar(
            HistoricoCartao(
                quadro_id=quadro.id,
                cartao_id=cartao.id,
                tipo_evento="movimentacao",
                raia_origem_id=raia_origem_id,
                coluna_origem_id=coluna_origem_id,
                raia_destino_id=raia.id,
                coluna_destino_id=coluna.id,
                usuario_id=usuario_id,
            )
        )
        quantidade = repositorio.contar_na_coluna(quadro.id, coluna.id)
        aviso_wip = None
        if coluna.limite_wip is not None and quantidade >= coluna.limite_wip:
            aviso_wip = (
                f"Limite WIP atingido: {quantidade} de {coluna.limite_wip} cartoes. "
                "A movimentacao continua permitida."
            )
        db.session.commit()
        return cartao, {}, aviso_wip
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroCartao("Nao foi possivel mover o cartao.") from erro


def _identificador_inteiro(valor):
    try:
        return int(valor)
    except (TypeError, ValueError):
        return None


def _validar_dados(quadro, dados):
    valores = {
        "identificador": dados.get("identificador", "").strip(),
        "nome": dados.get("nome", "").strip(),
        "data_limite": dados.get("data_limite", "").strip(),
        "prioridade": dados.get("prioridade", "").strip(),
        "descricao": dados.get("descricao", "").strip(),
    }
    erros = {}
    rotulos = {
        "identificador": "o identificador",
        "nome": "o nome",
        "data_limite": "a data limite",
        "prioridade": "a prioridade",
        "descricao": "a descricao",
    }
    for campo, rotulo in rotulos.items():
        if not valores[campo]:
            erros[campo] = f"Informe {rotulo}."

    if valores["data_limite"]:
        try:
            data = date.fromisoformat(valores["data_limite"])
            if data.isoformat() != valores["data_limite"]:
                raise ValueError
        except ValueError:
            erros["data_limite"] = "Informe uma data valida no formato AAAA-MM-DD."
    if valores["prioridade"] and valores["prioridade"] not in PRIORIDADES:
        erros["prioridade"] = "Selecione baixa, media ou alta."

    responsavel_texto = dados.get("responsavel_id", "").strip()
    try:
        responsavel_id = int(responsavel_texto)
    except (TypeError, ValueError):
        responsavel_id = None
    if responsavel_id is None:
        erros["responsavel_id"] = "Selecione o responsavel."
    elif repositorio.participante_do_projeto(quadro.projeto_id, responsavel_id) is None:
        erros["responsavel_id"] = "O responsavel deve participar do projeto."
    valores["responsavel_id"] = responsavel_id
    return valores, erros
