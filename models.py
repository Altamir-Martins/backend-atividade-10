# models.py
# Autor: Altamir Martins
# Descrição: Definição do modelo de dados para a API CRUD de itens.

from flask_sqlalchemy import SQLAlchemy


banco_dados = SQLAlchemy()


class Item(banco_dados.Model):
    id = banco_dados.Column(banco_dados.Integer, primary_key=True)
    nome = banco_dados.Column(banco_dados.String(100), nullable=False)
    descricao = banco_dados.Column(banco_dados.String(200), nullable=True)

    def converter_para_dicionario(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
        }
