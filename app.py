# app.py
# Autor: Altamir Martins
# Descrição: Aplicação principal da API Flask CRUD para gerenciamento de itens.

from flask import Flask, jsonify, request

from models import Item, banco_dados

aplicacao = Flask(__name__)

aplicacao.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
aplicacao.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


banco_dados.init_app(aplicacao)


with aplicacao.app_context():
    banco_dados.create_all()


@aplicacao.route("/items", methods=["GET"])
def listar_itens():
    registros = Item.query.all()
    return jsonify([registro.converter_para_dicionario() for registro in registros]), 200


@aplicacao.route("/items", methods=["POST"])
def cadastrar_item():
    dados = request.get_json(silent=True) or {}
    nome_informado = dados.get("nome")
    descricao_informada = dados.get("descricao", "")

    if not nome_informado or not str(nome_informado).strip():
        return jsonify({"error": "O campo 'nome' é obrigatório."}), 400

    novo_item = Item(nome=nome_informado.strip(), descricao=descricao_informada)
    banco_dados.session.add(novo_item)
    banco_dados.session.commit()

    return jsonify(novo_item.converter_para_dicionario()), 201


@aplicacao.route("/items/<int:identificador_item>", methods=["GET"])
def obter_item(identificador_item):
    registro = banco_dados.session.get(Item, identificador_item)

    if not registro:
        return jsonify({"error": "Item não encontrado."}), 404

    return jsonify(registro.converter_para_dicionario()), 200


@aplicacao.route("/items/<int:identificador_item>", methods=["PUT"])
def atualizar_item(identificador_item):
    registro = banco_dados.session.get(Item, identificador_item)

    if not registro:
        return jsonify({"error": "Item não encontrado."}), 404

    dados = request.get_json(silent=True) or {}
    nome_informado = dados.get("nome", registro.nome)
    descricao_informada = dados.get("descricao", registro.descricao)

    if not nome_informado or not str(nome_informado).strip():
        return jsonify({"error": "O campo 'nome' é obrigatório."}), 400

    registro.nome = nome_informado.strip()
    registro.descricao = descricao_informada
    banco_dados.session.commit()

    return jsonify(registro.converter_para_dicionario()), 200


@aplicacao.route("/items/<int:identificador_item>", methods=["DELETE"])
def remover_item(identificador_item):
    registro = banco_dados.session.get(Item, identificador_item)

    if not registro:
        return jsonify({"error": "Item não encontrado."}), 404

    banco_dados.session.delete(registro)
    banco_dados.session.commit()

    return jsonify({"message": "Item removido com sucesso."}), 200


if __name__ == "__main__":
    aplicacao.run(debug=True)
