from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from sqlalchemy.exc import SQLAlchemyError
from werkzeug.security import generate_password_hash

from app.extensions import db
from app.modelos import (
    Cartao,
    Coluna,
    HistoricoCartao,
    Projeto,
    Quadro,
    Raia,
    Usuario,
    UsuarioProjeto,
)
from app.repositorios import administracao as repositorio


class ErroAdministracao(Exception):
    pass


@dataclass(frozen=True)
class ResultadoSeed:
    usuario_criado: bool
    projeto_criado: bool
    participacao_criada: bool


@dataclass(frozen=True)
class ResultadoCarga:
    projeto_id: int
    quadro_id: int
    cartoes: int
    movimentacoes: int
    emails: tuple[str, ...]


NOME_PROJETO_CARGA = "[CARGA ETAPA 9] Projeto de desempenho"
NOME_QUADRO_CARGA = "[CARGA ETAPA 9] Quadro com dados gerados"
EMAILS_CARGA = tuple(
    f"carga.etapa9.usuario{numero}@example.invalid" for numero in range(1, 6)
)


def preparar_dados_demonstrativos(nome, email, senha, nome_projeto):
    nome = nome.strip()
    email = email.strip().lower()
    nome_projeto = nome_projeto.strip()
    if not nome or not email or not senha or not nome_projeto:
        raise ErroAdministracao("Todos os campos sao obrigatorios.")

    try:
        usuario = repositorio.buscar_usuario_por_email(email)
        usuario_criado = usuario is None
        if usuario_criado:
            usuario = Usuario(
                nome=nome,
                email=email,
                senha_hash=generate_password_hash(senha),
            )
            repositorio.adicionar(usuario)

        projeto = repositorio.buscar_projeto_por_nome(nome_projeto)
        projeto_criado = projeto is None
        if projeto_criado:
            projeto = Projeto(nome=nome_projeto)
            repositorio.adicionar(projeto)

        db.session.flush()
        participacao_criada = (
            repositorio.buscar_participacao(usuario.id, projeto.id) is None
        )
        if participacao_criada:
            repositorio.adicionar(
                UsuarioProjeto(usuario_id=usuario.id, projeto_id=projeto.id)
            )

        db.session.commit()
        return ResultadoSeed(
            usuario_criado=usuario_criado,
            projeto_criado=projeto_criado,
            participacao_criada=participacao_criada,
        )
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroAdministracao(
            "Nao foi possivel preparar os dados demonstrativos."
        ) from erro


def associar_usuario_ao_projeto(email, nome_projeto):
    email = email.strip().lower()
    nome_projeto = nome_projeto.strip()
    if not email or not nome_projeto:
        raise ErroAdministracao("E-mail e nome do projeto sao obrigatorios.")

    try:
        usuario = repositorio.buscar_usuario_por_email(email)
        if usuario is None:
            raise ErroAdministracao("Usuario nao encontrado.")

        projeto = repositorio.buscar_projeto_por_nome(nome_projeto)
        if projeto is None:
            raise ErroAdministracao("Projeto nao encontrado.")

        if repositorio.buscar_participacao(usuario.id, projeto.id) is not None:
            db.session.rollback()
            return False

        repositorio.adicionar(
            UsuarioProjeto(usuario_id=usuario.id, projeto_id=projeto.id)
        )
        db.session.commit()
        return True
    except ErroAdministracao:
        db.session.rollback()
        raise
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroAdministracao("Nao foi possivel associar usuario e projeto.") from erro


def preparar_carga_demonstrativa(senha, quantidade_cartoes, quantidade_movimentacoes):
    if not senha:
        raise ErroAdministracao("A senha das contas de carga e obrigatoria.")
    if not 1 <= quantidade_cartoes <= 300:
        raise ErroAdministracao("A quantidade de cartoes deve estar entre 1 e 300.")
    if not 0 <= quantidade_movimentacoes <= 1000:
        raise ErroAdministracao("A quantidade de movimentacoes deve estar entre 0 e 1.000.")

    try:
        projetos = repositorio.listar_projetos_por_nome(NOME_PROJETO_CARGA)
        if len(projetos) > 1:
            raise ErroAdministracao(
                "Existe mais de um projeto reservado para a carga da Etapa 9."
            )
        projeto = projetos[0] if projetos else Projeto(nome=NOME_PROJETO_CARGA)
        if not projetos:
            repositorio.adicionar(projeto)
            db.session.flush()

        usuarios = []
        senha_hash = generate_password_hash(senha)
        for numero, email in enumerate(EMAILS_CARGA, start=1):
            usuario = repositorio.buscar_usuario_por_email(email)
            if usuario is None:
                usuario = Usuario(
                    nome=f"Usuario de carga {numero}",
                    email=email,
                    senha_hash=senha_hash,
                )
                repositorio.adicionar(usuario)
                db.session.flush()
            else:
                usuario.senha_hash = senha_hash
            usuarios.append(usuario)
            if repositorio.buscar_participacao(usuario.id, projeto.id) is None:
                repositorio.adicionar(
                    UsuarioProjeto(usuario_id=usuario.id, projeto_id=projeto.id)
                )

        quadros_anteriores = repositorio.listar_quadros_por_nome(
            projeto.id, NOME_QUADRO_CARGA
        )
        for quadro_anterior in quadros_anteriores:
            repositorio.excluir(quadro_anterior)
        db.session.flush()

        quadro = Quadro(
            projeto_id=projeto.id,
            nome=NOME_QUADRO_CARGA,
            descricao="Dados gerados exclusivamente pelo comando carga-demo.",
        )
        repositorio.adicionar(quadro)
        db.session.flush()

        colunas = [
            Coluna(quadro_id=quadro.id, nome=nome, ordem=ordem)
            for ordem, nome in enumerate(("A Fazer", "Fazendo", "Feito"))
        ]
        raias = [
            Raia(quadro_id=quadro.id, nome=nome, ordem=ordem)
            for ordem, nome in enumerate(("Planejado", "Expedite", "Manutencao"))
        ]
        db.session.add_all([*colunas, *raias])
        db.session.flush()
        indice_coluna = {coluna.id: indice for indice, coluna in enumerate(colunas)}

        inicio = datetime.now(timezone.utc) - timedelta(days=7)
        cartoes = []
        historicos = []
        for indice in range(quantidade_cartoes):
            criado_em = _formatar_instante(inicio + timedelta(seconds=indice))
            cartao = Cartao(
                quadro_id=quadro.id,
                identificador=f"CARGA-{indice + 1:03d}",
                nome=f"Cartao gerado {indice + 1:03d}",
                responsavel_id=usuarios[indice % len(usuarios)].id,
                data_limite=(inicio.date() + timedelta(days=30)).isoformat(),
                prioridade=("baixa", "media", "alta")[indice % 3],
                descricao="Dado gerado exclusivamente para a carga manual da Etapa 9.",
                raia_id=raias[indice % len(raias)].id,
                coluna_id=colunas[0].id,
                criado_em=criado_em,
                atualizado_em=criado_em,
            )
            repositorio.adicionar(cartao)
            cartoes.append(cartao)
        db.session.flush()

        for cartao in cartoes:
            historicos.append(
                HistoricoCartao(
                    quadro_id=quadro.id,
                    cartao_id=cartao.id,
                    tipo_evento="criacao",
                    raia_origem_id=None,
                    coluna_origem_id=None,
                    raia_destino_id=cartao.raia_id,
                    coluna_destino_id=cartao.coluna_id,
                    usuario_id=cartao.responsavel_id,
                    ocorrido_em=cartao.criado_em,
                )
            )

        for indice in range(quantidade_movimentacoes):
            cartao = cartoes[indice % len(cartoes)]
            coluna_origem_id = cartao.coluna_id
            raia_origem_id = cartao.raia_id
            coluna_destino = colunas[(indice_coluna[coluna_origem_id] + 1) % 3]
            raia_destino = raias[(indice // len(cartoes)) % len(raias)]
            ocorrido_em = _formatar_instante(
                inicio + timedelta(seconds=quantidade_cartoes + indice)
            )
            historicos.append(
                HistoricoCartao(
                    quadro_id=quadro.id,
                    cartao_id=cartao.id,
                    tipo_evento="movimentacao",
                    raia_origem_id=raia_origem_id,
                    coluna_origem_id=coluna_origem_id,
                    raia_destino_id=raia_destino.id,
                    coluna_destino_id=coluna_destino.id,
                    usuario_id=usuarios[indice % len(usuarios)].id,
                    ocorrido_em=ocorrido_em,
                )
            )
            cartao.coluna_id = coluna_destino.id
            cartao.raia_id = raia_destino.id
            cartao.atualizado_em = ocorrido_em

        db.session.add_all(historicos)
        db.session.commit()
        return ResultadoCarga(
            projeto_id=projeto.id,
            quadro_id=quadro.id,
            cartoes=quantidade_cartoes,
            movimentacoes=quantidade_movimentacoes,
            emails=EMAILS_CARGA,
        )
    except ErroAdministracao:
        db.session.rollback()
        raise
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroAdministracao(
            "Nao foi possivel preparar a carga demonstrativa."
        ) from erro


def _formatar_instante(instante):
    return instante.strftime("%Y-%m-%d %H:%M:%S")
