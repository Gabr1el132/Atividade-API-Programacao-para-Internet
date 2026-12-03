# API de Filmes

Trabalho final de Programação para Internet (UENP). Projeto Django com uma API
de filmes (feita só com `JsonResponse`) e uma página que consome a API com
`fetch`, sem recarregar a página.

## Como rodar

1. `python -m venv venv`
2. `venv\Scripts\activate` (Linux/macOS: `source venv/bin/activate`)
3. `pip install -r requirements.txt`
4. `python manage.py migrate`
5. `python manage.py loaddata dados.json`
6. `python manage.py runserver`

Depois acesse:

- Página: http://127.0.0.1:8000/
- API: http://127.0.0.1:8000/api/filmes/
- Admin: http://127.0.0.1:8000/admin/

## Dados de teste

Os registros de teste (4 filmes e o usuário admin) estão no arquivo
`dados.json`, gerado para uso com o `loaddata` (passo 5 acima).

## Admin

Usuário: admin
Senha: admin12345

## Model

`Filme`: `titulo` (texto), `diretor` (texto), `ano` (inteiro) e `assistido`
(verdadeiro/falso, padrão `False`).

## Rotas da API

| Método | URL               | Descrição         | Respostas     |
|--------|-------------------|-------------------|---------------|
| GET    | /api/filmes/      | Lista os filmes   | 200           |
| POST   | /api/filmes/      | Cadastra um filme | 201, 400      |
| GET    | /api/filmes/<id>/ | Busca um filme    | 200, 404      |
| PUT    | /api/filmes/<id>/ | Altera um filme   | 200, 400, 404 |
| DELETE | /api/filmes/<id>/ | Exclui um filme   | 204, 404      |

Exemplo de corpo para o POST:

```json
{"titulo": "Matrix", "diretor": "Lana e Lilly Wachowski", "ano": 1999}
```

## Estrutura

```
config/            configurações do projeto e urls principais
filmes/models.py   model Filme
filmes/views.py    views da API (JsonResponse) e da página
filmes/urls.py     rotas da API e da página
filmes/templates/  página que consome a API (index.html)
```
# Atividade-API-Programacao-para-Internet
