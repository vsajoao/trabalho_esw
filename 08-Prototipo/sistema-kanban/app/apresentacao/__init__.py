from flask import Blueprint


apresentacao_bp = Blueprint("apresentacao", __name__)

from app.apresentacao import routes
