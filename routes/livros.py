from flask import Blueprint, jsonify, abort, request
from database import conectar_banco

livros_bp = Blueprint("livros", __name__)


def confere_eba():

    conexao = conectar_banco()

    alvo = conexao.execute("""
        SELECT id
        FROM livros
        WHERE id = ?
        """, (id,)).fetchone()

    if alvo is None:
        conexao.close()

        return jsonify({
           "Aviso": "Livro nao encontrado",
        }), 404

    conexao.close()



@livros_bp.route("/pesquisa", methods=["GET"])
def listar_livros():

    confere_eba()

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

    confere_eba()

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


@livros_bp.route("/livros", methods=["POST"])
def cadastrar_livro():
    dados = request.get_json()
    titulo = dados["titulo"]
    ano = dados["ano"]
    autorid = dados["autorid"]

    conexao = conectar_banco()

    autor = conexao.execute("""
        SELECT id
        FROM autores
        WHERE id = ?
        """, (autorid,)).fetchone()

    if autor is None:
        conexao.close()

        return jsonify({
           "Aviso": "Autor nao encontrado",
        }), 404

    conexao.execute("""
        INSERT INTO livros
        (titulo, ano, autorid)
        VALUES (?, ?, ?)
    """, (titulo, ano, autorid))

    conexao.commit()

    conexao.close()

    return jsonify({
        "Aviso": "Livro cadastrado com sucesso"
    }), 201


@livros_bp.route("/livros/<int:id>", methods=["PUT"])
def atualizar_livro(id):
    dados = request.get_json()
    titulo = dados["titulo"]
    ano = dados["ano"]
    autorid = dados["autorid"]

    confere_eba()

    conexao = conectar_banco()

    autor = conexao.execute("""
        SELECT id
        FROM autores
        WHERE id = ?
        """, (autorid,)).fetchone()

    if autor is None:
        conexao.close()

        return jsonify({
           "Aviso": "Autor nao encontrado",
        }), 404

    resultado = conexao.execute("""
        UPDATE livros
        SET
            titulo = ?,
            ano = ?,
            autorid = ?
        WHERE id = ?
    """, (titulo, ano, autorid, id))

    conexao.commit()
    conexao.close()

    if resultado.rowcount == 0:


        return jsonify({
            "Aviso": "cade"
        }), 404

    return jsonify({
        "Aviso": "o macaco digitou certo agora"
    }), 201

@livros_bp.route("/livros/<int:id>", methods=["DELETE"])
def excluir_livros(id):

    confere_eba()

    conexao = conectar_banco()

    resultado = conexao.execute(
        "DELETE FROM livros WHERE id = ?",
        (id,)
    )

    conexao.commit()

    conexao.close()

    if resultado.rowcount==0:
        return jsonify({
            "Aviso": "Livro não encontrado"
        }), 404

    return jsonify({
        "Aviso": "Livro deletado com sucesso"
    })
