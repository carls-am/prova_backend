from flask import Flask, jsonify
from routes.autores import autores_bp
from routes.livros import livros_bp

app = Flask(__name__)

app.register_blueprint(autores_bp)
app.register_blueprint(livros_bp)

@app.route("/", methods=["GET"])
def inicio():
    return jsonify ({
        "Aviso": "prova"
        }), 200

@app.errorhandler(404)
def erro(erro):
    return jsonify({
        "erro": True,
        "Aviso": "Rota não encontrada",
        "Status": 404
    })

if __name__ == "__main__":
    app.run(debug=True)