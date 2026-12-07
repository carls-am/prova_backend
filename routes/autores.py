from flask import Blueprint, jsonify, abort, request
from database import conectar_banco

autores_bp = Blueprint("autores", __name__)

def confere_eba():

    conexao = conectar_banco()

    alvo = conexao.execute("""
        SELECT id
        FROM autores
        WHERE id = ?
        """, (id,)).fetchone()

    if alvo is None:
        conexao.close()

        return jsonify({
           "Aviso": "Autor nao encontrado",
        }), 404

    conexao.close()


@autores_bp.route("/autores", methods=["GET"])
def listar_autores():

    confere_eba()
    conexao = conectar_banco()
    try:
    
        autores = conexao.execute("""
        SELECT * FROM autores
        ORDER BY id
        """
        ).fetchall()

        resultado = []

        for autor in autores:
            resultado.append({
            "id": autor["id"],
            "nome": autor["nome"],
            "nacionalidade": autor["nacionalidade"]
        })

        return jsonify(resultado), 200

    finally:
        conexao.close()

@autores_bp.route("/autores/<int:id>", methods=["GET"])
def buscar_autor(id):

    confere_eba()
    conexao = conectar_banco()

    autor = conexao.execute(
        "SELECT * FROM autores where id = ?", (id,)
    ).fetchone()

    if autor is None:
        abort(404)

    return jsonify({
            "id": autor["id"],
            "nome": autor["nome"],
            "nacionalidade": autor["nacionalidade"]
        }), 200

@autores_bp.route("/autores", methods=["POST"])
def cadastrar_autor():

    dados = request.get_json()

    nome = dados["nome"]
    nacionalidade = dados["nacionalidade"]

    conexao = conectar_banco()
    cursor = conexao.execute(
        """
        INSERT INTO autores
        (nome, nacionalidade)
        VALUES (?, ?)
        """, (nome, nacionalidade)
    )

    conexao.commit()
    conexao.close()
    return jsonify({
        "Aviso": "Autor cadastrado com sucesso morra imediatamente"
    }), 201

@autores_bp.route("/autores/<int:id>", methods=["PUT"])
def atualizar_autor(id):
    dados = request.get_json()

    nome = dados["nome"]
    nacionalidade = dados["nacionalidade"]

    confere_eba()
    conexao = conectar_banco()
    resultado = conexao.execute(
        """
        UPDATE autores
        SET
            nome = ?,
            nacionalidade = ?
        WHERE id = ?
        """,(nome, nacionalidade, id)
    )

    conexao.commit()
    conexao.close()

    if resultado.rowcount == 0:
        return jsonify({
            "Aviso": "Autor nao encontrado"
        }), 404
    return jsonify({
        "Aviso": "Autor modificado"
    })

@autores_bp.route("/autores/<int:id>", methods=["DELETE"])
def excluir_autor(id):

    confere_eba()
    conexao = conectar_banco()

    resultado = conexao.execute(
        "DELETE FROM autores WHERE id = ?",
        (id,)
    )

    conexao.commit()

    conexao.close()

    if resultado.rowcount == 0:
        return jsonify({
            "Aviso": "Autor não encontrado"
        }), 404

    return jsonify({
        "Aviso": "Autor deletado com sucesso"
    })
