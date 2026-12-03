# API Ristretto

API REST para gerenciar pedidos de orçamento de eventos de uma empresa de café e bebidas: clientes, eventos e dados relacionados (duração, categoria, canal, serviços, detalhes social/corporativo e bebidas).

Projeto Final de Programação para Internet.

- **API:** https://ristretto-api-ppi.vercel.app/api/v1/
- **Documentação (Swagger):** https://ristretto-api-ppi.vercel.app/api/v1/docs

## Tecnologias

Python, Django 6.1, Django REST Framework, django-filter, drf-spectacular, PostgreSQL, Vercel.

## Como executar localmente (Windows, CMD)

```
git clone https://github.com/Ceu-c3u/Ristretto-PPI.git
cd ristretto
git checkout api-ristretto
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz (não é versionado):

```
SECRET_KEY=uma-chave-longa-e-aleatoria
DEBUG=True

```

Depois:

```
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Sem `DATABASE_URL`, o projeto usa SQLite local.

## Variáveis de ambiente (produção)

| Variável | Uso |
|---|---|
| `SECRET_KEY` | chave secreta do Django |
| `DEBUG` | `False` em produção |
| `DATABASE_URL` | conexão com o PostgreSQL |
| `ALLOWED_HOSTS` | domínios permitidos |
| `CSRF_TRUSTED_ORIGINS` | origens confiáveis (com `https://`) |
| `RESEND_API_KEY` | envio de e-mails (opcional) |
| `EMAIL_DESTINO` | destinatários dos avisos |

## Autenticação

A API usa token e exige usuário administrador.

1. `POST /api/v1/token` com `{"username": "...", "password": "..."}`
2. Envie o header `Authorization: Token SEU_TOKEN` nas demais requisições.

Sem token, a API responde 401. Com usuário comum, 403.

## Endpoints

CRUD completo (GET, POST, PUT, PATCH, DELETE) em `/api/v1/`:

`clientes` · `eventos` · `duracoes` · `categorias` · `canais` · `servicos` · `sociais` · `corporativos` · `bebidas`

Clientes são identificados pelo e-mail (`/api/v1/clientes/{email}`). Os demais, pelo id.

Filtros, busca e ordenação (ex.: `?search=maria`, `?ordering=-nome`) estão disponíveis em clientes, eventos e durações.

## Testes

Testes manuais com Postman e Swagger UI, descritos no relatório de testes entregue com o projeto.

## Autor

_(Céu Tavares Coêlho)_
