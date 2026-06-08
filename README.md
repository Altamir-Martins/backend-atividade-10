# Flask CRUD API — Atividade 10

**Autor:** Altamir Martins  
**Disciplina:** Backend  
**Descrição:** API RESTful desenvolvida em Flask para operações CRUD (criar, listar, atualizar e deletar) de itens, utilizando SQLite como banco de dados e SQLAlchemy como ORM.

## Como rodar

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

2. Execute a aplicação:
   ```bash
   python app.py
   ```

A API ficará disponível em:
```text
http://127.0.0.1:5000
```

## Rotas

### Criar item
POST /items

Exemplo com curl:
```bash
curl -X POST http://127.0.0.1:5000/items \
  -H "Content-Type: application/json" \
  -d '{"nome":"Caneta","descricao":"Caneta azul"}'
```

### Listar itens
GET /items

```bash
curl http://127.0.0.1:5000/items
```

### Buscar item por ID
GET /items/1

```bash
curl http://127.0.0.1:5000/items/1
```

### Atualizar item
PUT /items/1

```bash
curl -X PUT http://127.0.0.1:5000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"nome":"Caneta Atualizada","descricao":"Caneta azul nova"}'
```

### Deletar item
DELETE /items/1

```bash
curl -X DELETE http://127.0.0.1:5000/items/1
```

## Testes

Para executar os testes unitários:
```bash
python -m unittest test_app.py
```

## Estrutura do Projeto

| Arquivo           | Descrição                                      |
|-------------------|-------------------------------------------------|
| `app.py`          | Aplicação principal com as rotas da API         |
| `models.py`       | Definição do modelo de dados (Item)             |
| `test_app.py`     | Testes unitários para o fluxo CRUD              |
| `requirements.txt`| Dependências do projeto                         |
