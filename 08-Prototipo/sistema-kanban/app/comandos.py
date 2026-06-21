import click
from flask import Flask
from sqlalchemy.exc import SQLAlchemyError

from app.extensions import db
from app.servicos.administracao import (
    ErroAdministracao,
    associar_usuario_ao_projeto,
    preparar_carga_demonstrativa,
    preparar_dados_demonstrativos,
)


def registrar_comandos(app: Flask):
    app.cli.add_command(init_db)
    app.cli.add_command(seed_demo)
    app.cli.add_command(associar_usuario)
    app.cli.add_command(carga_demo)


@click.command("init-db")
def init_db():
    """Cria as tabelas ausentes sem remover os dados existentes."""
    try:
        db.create_all()
    except SQLAlchemyError as erro:
        db.session.rollback()
        raise click.ClickException(
            "Nao foi possivel inicializar o banco de dados."
        ) from erro
    click.echo("Banco de dados inicializado; dados existentes foram preservados.")


@click.command("seed-demo")
def seed_demo():
    """Prepara um usuario e um projeto para a demonstracao."""
    nome = click.prompt("Nome do usuario", type=str)
    email = click.prompt("E-mail", type=str)
    senha = click.prompt("Senha", type=str, hide_input=True, confirmation_prompt=True)
    nome_projeto = click.prompt("Nome do projeto", type=str)

    try:
        resultado = preparar_dados_demonstrativos(nome, email, senha, nome_projeto)
    except ErroAdministracao as erro:
        raise click.ClickException(str(erro)) from erro

    if not any(
        (
            resultado.usuario_criado,
            resultado.projeto_criado,
            resultado.participacao_criada,
        )
    ):
        click.echo("Os dados demonstrativos ja existem; nenhuma duplicacao foi criada.")
        return

    click.echo("Dados demonstrativos preparados com sucesso.")


@click.command("associar-usuario")
@click.option("--email", prompt="E-mail do usuario", help="E-mail de uma conta existente.")
@click.option(
    "--projeto",
    prompt="Nome do projeto",
    help="Nome exato de um projeto existente.",
)
def associar_usuario(email, projeto):
    """Associa uma conta existente a um projeto existente."""
    try:
        criada = associar_usuario_ao_projeto(email, projeto)
    except ErroAdministracao as erro:
        raise click.ClickException(str(erro)) from erro

    if criada:
        click.echo("Usuario associado ao projeto com sucesso.")
    else:
        click.echo("O usuario ja esta associado ao projeto; nenhuma duplicacao foi criada.")


@click.command("carga-demo")
@click.option(
    "--cartoes",
    type=click.IntRange(1, 300),
    default=300,
    show_default=True,
    help="Quantidade de cartoes gerados no quadro reservado.",
)
@click.option(
    "--movimentacoes",
    type=click.IntRange(0, 1000),
    default=1000,
    show_default=True,
    help="Quantidade de movimentacoes geradas no historico.",
)
def carga_demo(cartoes, movimentacoes):
    """Recria a carga isolada usada na validacao manual da Etapa 9."""
    senha = click.prompt(
        "Senha das cinco contas de carga",
        type=str,
        hide_input=True,
        confirmation_prompt=True,
    )
    try:
        resultado = preparar_carga_demonstrativa(senha, cartoes, movimentacoes)
    except ErroAdministracao as erro:
        raise click.ClickException(str(erro)) from erro

    click.echo(
        f"Carga preparada: projeto {resultado.projeto_id}, quadro {resultado.quadro_id}, "
        f"{resultado.cartoes} cartoes e {resultado.movimentacoes} movimentacoes."
    )
    click.echo("Contas participantes:")
    for email in resultado.emails:
        click.echo(f"- {email}")
