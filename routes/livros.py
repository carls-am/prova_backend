from flask import Blueprint, jsonify, abort, request
from database import conectar_banco

livros_bp = Blueprint("livros", __name__)

@livros_bp.route("/pesquisa", methods=["GET"])
def listar_livros():

    conexao = conectar_banco()

    livros = conexao.execute("""
        SELECT * FROM livros
        ORDER BY id
    """
    ).fetchall()

    conexao.close()

    return jsonify([
        dict(livro)
        for livro in livros
        ])


@livros_bp.route("/livros/<int:id>", methods=["GET"])
def buscar_livro(id):

    conexao = conectar_banco()

    livro = conexao.execute("""
        SELECT * FROM livros WHERE id = ?
        """, (id,)
    ).fetchone()

    conexao.close()

    if livro is None:
        return jsonify({
            "Aviso": "Livro não encontrado"
        }), 404

    return jsonify(dict(livro))

