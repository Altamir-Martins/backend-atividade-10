# test_app.py
# Autor: Altamir Martins
# Descrição: Testes unitários para a API CRUD de itens.

import unittest

from app import aplicacao, banco_dados


class TesteCrudItem(unittest.TestCase):
    def setUp(self):
        self.cliente = aplicacao.test_client()
        self.contexto_app = aplicacao.app_context()
        self.contexto_app.push()
        banco_dados.drop_all()
        banco_dados.create_all()

    def tearDown(self):
        banco_dados.session.remove()
        banco_dados.drop_all()
        self.contexto_app.pop()

    def test_crud_flow(self):
        resposta_criacao = self.cliente.post('/items', json={'nome': 'Caneta', 'descricao': 'Azul'})
        self.assertEqual(resposta_criacao.status_code, 201)
        item_criado = resposta_criacao.get_json()
        self.assertEqual(item_criado['nome'], 'Caneta')
        id_item = item_criado['id']

        resposta_listagem = self.cliente.get('/items')
        self.assertEqual(resposta_listagem.status_code, 200)
        self.assertGreaterEqual(len(resposta_listagem.get_json()), 1)

        resposta_consulta = self.cliente.get(f'/items/{id_item}')
        self.assertEqual(resposta_consulta.status_code, 200)
        self.assertEqual(resposta_consulta.get_json()['id'], id_item)

        resposta_atualizacao = self.cliente.put(f'/items/{id_item}', json={'nome': 'Caneta Atualizada', 'descricao': 'Nova'})
        self.assertEqual(resposta_atualizacao.status_code, 200)
        self.assertEqual(resposta_atualizacao.get_json()['nome'], 'Caneta Atualizada')

        resposta_exclusao = self.cliente.delete(f'/items/{id_item}')
        self.assertEqual(resposta_exclusao.status_code, 200)
        self.assertIn('sucesso', resposta_exclusao.get_json()['message'])

        resposta_nao_encontrado = self.cliente.get(f'/items/{id_item}')
        self.assertEqual(resposta_nao_encontrado.status_code, 404)


if __name__ == '__main__':
    unittest.main()
