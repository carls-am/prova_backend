from flask import Blueprint, jsonify
from database import conectar_banco

autores_bp = Blueprint("autores", __name__)

