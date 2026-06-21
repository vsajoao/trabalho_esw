from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import event
from sqlalchemy.engine import Engine


db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "apresentacao.login"
login_manager.login_message = "Faca login para acessar esta pagina."
login_manager.login_message_category = "aviso"


@event.listens_for(Engine, "connect")
def configurar_sqlite(dbapi_connection, _connection_record):
    if dbapi_connection.__class__.__module__ != "sqlite3":
        return

    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.execute("PRAGMA journal_mode = WAL")
    cursor.execute("PRAGMA busy_timeout = 5000")
    cursor.close()


@login_manager.user_loader
def load_user(user_id):
    from app.modelos import Usuario

    try:
        return db.session.get(Usuario, int(user_id))
    except (TypeError, ValueError):
        return None
