import re

from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db
from app.modelos import Usuario
from app.repositorios import acesso as repositorio


PADRAO_EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


class ErroAcesso(Exception):
    pass


def cadastrar_usuario(nome, email, senha, confirmacao):
    nome = nome.strip()
    email = email.strip().lower()

    erros = {}
    if not nome:
        erros["nome"] = "Informe o nome."
    if not email:
        erros["email"] = "Informe o e-mail."
    elif not PADRAO_EMAIL.fullmatch(email):
        erros["email"] = "Informe um e-mail valido."
    elif repositorio.buscar_usuario_por_email(email) is not None:
        erros["email"] = "Ja existe uma conta com este e-mail."
    if not senha:
        erros["senha"] = "Informe a senha."
    if not confirmacao:
        erros["confirmacao"] = "Confirme a senha."
    elif senha != confirmacao:
        erros["confirmacao"] = "A confirmacao deve ser igual a senha."

    if erros:
        return erros

    try:
        repositorio.adicionar(
            Usuario(
                nome=nome,
                email=email,
                senha_hash=generate_password_hash(senha),
            )
        )
        db.session.commit()
        return {}
    except IntegrityError:
        db.session.rollback()
        return {"email": "Ja existe uma conta com este e-mail."}
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise ErroAcesso("Nao foi possivel criar a conta.") from erro


def autenticar_usuario(email, senha):
    email = email.strip().lower()
    if not email or not senha:
        return None

    usuario = repositorio.buscar_usuario_por_email(email)
    if usuario is None or not check_password_hash(usuario.senha_hash, senha):
        return None
    return usuario


def listar_projetos_participantes(usuario_id):
    return repositorio.listar_projetos_do_usuario(usuario_id)


def obter_projeto_autorizado(usuario_id, projeto_id):
    projeto = repositorio.buscar_projeto_participante(usuario_id, projeto_id)
    if projeto is None:
        raise ErroAcesso("Projeto indisponivel.")
    return projeto
