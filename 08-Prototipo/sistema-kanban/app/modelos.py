from flask_login import UserMixin
from sqlalchemy import CheckConstraint, ForeignKey, ForeignKeyConstraint, Index, UniqueConstraint, text

from app.extensions import db


class Usuario(UserMixin, db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.Text, nullable=False)
    email = db.Column(db.Text(collation="NOCASE"), nullable=False, unique=True)
    senha_hash = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class Projeto(db.Model):
    __tablename__ = "projetos"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.Text, nullable=False)
    descricao = db.Column(db.Text)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class UsuarioProjeto(db.Model):
    __tablename__ = "usuarios_projetos"
    __table_args__ = (
        Index("idx_usuarios_projetos_projeto", "projeto_id", "usuario_id"),
    )

    usuario_id = db.Column(
        db.Integer,
        ForeignKey("usuarios.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    projeto_id = db.Column(
        db.Integer,
        ForeignKey("projetos.id", ondelete="RESTRICT"),
        primary_key=True,
    )
    associado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class Quadro(db.Model):
    __tablename__ = "quadros"
    __table_args__ = (Index("idx_quadros_projeto", "projeto_id"),)

    id = db.Column(db.Integer, primary_key=True)
    projeto_id = db.Column(
        db.Integer,
        ForeignKey("projetos.id", ondelete="RESTRICT"),
        nullable=False,
    )
    nome = db.Column(db.Text, nullable=False)
    descricao = db.Column(db.Text)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    atualizado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class Raia(db.Model):
    __tablename__ = "raias"
    __table_args__ = (
        UniqueConstraint("quadro_id", "ordem"),
        UniqueConstraint("quadro_id", "id"),
        CheckConstraint("ordem >= 0"),
    )

    id = db.Column(db.Integer, primary_key=True)
    quadro_id = db.Column(
        db.Integer,
        ForeignKey("quadros.id", ondelete="CASCADE"),
        nullable=False,
    )
    nome = db.Column(db.Text, nullable=False)
    ordem = db.Column(db.Integer, nullable=False)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class Coluna(db.Model):
    __tablename__ = "colunas"
    __table_args__ = (
        UniqueConstraint("quadro_id", "nome"),
        UniqueConstraint("quadro_id", "ordem"),
        UniqueConstraint("quadro_id", "id"),
        CheckConstraint("nome IN ('A Fazer', 'Fazendo', 'Feito')"),
        CheckConstraint("ordem >= 0"),
        CheckConstraint("limite_wip IS NULL OR limite_wip >= 0"),
    )

    id = db.Column(db.Integer, primary_key=True)
    quadro_id = db.Column(
        db.Integer,
        ForeignKey("quadros.id", ondelete="CASCADE"),
        nullable=False,
    )
    nome = db.Column(db.Text, nullable=False)
    ordem = db.Column(db.Integer, nullable=False)
    limite_wip = db.Column(db.Integer)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class Cartao(db.Model):
    __tablename__ = "cartoes"
    __table_args__ = (
        UniqueConstraint("quadro_id", "identificador"),
        UniqueConstraint("quadro_id", "id"),
        CheckConstraint(
            "length(data_limite) = 10 "
            "AND data_limite GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]' "
            "AND date(data_limite, '+0 days') = data_limite"
        ),
        CheckConstraint("prioridade IN ('baixa', 'media', 'alta')"),
        ForeignKeyConstraint(
            ["quadro_id", "raia_id"],
            ["raias.quadro_id", "raias.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        ForeignKeyConstraint(
            ["quadro_id", "coluna_id"],
            ["colunas.quadro_id", "colunas.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        Index("idx_cartoes_posicao", "quadro_id", "coluna_id", "raia_id"),
        Index("idx_cartoes_responsavel", "responsavel_id"),
    )

    id = db.Column(db.Integer, primary_key=True)
    quadro_id = db.Column(
        db.Integer,
        ForeignKey("quadros.id", ondelete="CASCADE"),
        nullable=False,
    )
    identificador = db.Column(db.Text, nullable=False)
    nome = db.Column(db.Text, nullable=False)
    responsavel_id = db.Column(
        db.Integer,
        ForeignKey("usuarios.id", ondelete="RESTRICT"),
        nullable=False,
    )
    data_limite = db.Column(db.Text, nullable=False)
    prioridade = db.Column(db.Text, nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    raia_id = db.Column(db.Integer, nullable=False)
    coluna_id = db.Column(db.Integer, nullable=False)
    criado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    atualizado_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))


class HistoricoCartao(db.Model):
    __tablename__ = "historico_cartoes"
    __table_args__ = (
        CheckConstraint("tipo_evento IN ('criacao', 'movimentacao')"),
        CheckConstraint(
            "(tipo_evento = 'criacao' AND raia_origem_id IS NULL "
            "AND coluna_origem_id IS NULL) OR "
            "(tipo_evento = 'movimentacao' AND raia_origem_id IS NOT NULL "
            "AND coluna_origem_id IS NOT NULL)"
        ),
        ForeignKeyConstraint(
            ["quadro_id", "cartao_id"],
            ["cartoes.quadro_id", "cartoes.id"],
            ondelete="CASCADE",
            deferrable=True,
            initially="DEFERRED",
        ),
        ForeignKeyConstraint(
            ["quadro_id", "raia_origem_id"],
            ["raias.quadro_id", "raias.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        ForeignKeyConstraint(
            ["quadro_id", "coluna_origem_id"],
            ["colunas.quadro_id", "colunas.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        ForeignKeyConstraint(
            ["quadro_id", "raia_destino_id"],
            ["raias.quadro_id", "raias.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        ForeignKeyConstraint(
            ["quadro_id", "coluna_destino_id"],
            ["colunas.quadro_id", "colunas.id"],
            ondelete="RESTRICT",
            deferrable=True,
            initially="DEFERRED",
        ),
        Index("idx_historico_cartao_tempo", "cartao_id", "ocorrido_em"),
        Index(
            "idx_historico_destino_tempo",
            "quadro_id",
            "coluna_destino_id",
            "ocorrido_em",
        ),
    )

    id = db.Column(db.Integer, primary_key=True)
    quadro_id = db.Column(db.Integer, nullable=False)
    cartao_id = db.Column(db.Integer, nullable=False)
    tipo_evento = db.Column(db.Text, nullable=False)
    raia_origem_id = db.Column(db.Integer)
    coluna_origem_id = db.Column(db.Integer)
    raia_destino_id = db.Column(db.Integer, nullable=False)
    coluna_destino_id = db.Column(db.Integer, nullable=False)
    usuario_id = db.Column(
        db.Integer,
        ForeignKey("usuarios.id", ondelete="RESTRICT"),
        nullable=False,
    )
    ocorrido_em = db.Column(db.Text, nullable=False, server_default=text("CURRENT_TIMESTAMP"))
