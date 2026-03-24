# Escola API (simples)

Projeto Django + DRF com API de estudantes, cursos e matriculas.

## O que foi implementado

- Modelos: `Estudante`, `Curso`, `Matricula`
- Rotas: estudantes, cursos, matriculas
- Rotas extras:
  - matriculas por estudante
  - matriculas por curso
- Validacoes:
  - CPF com 11 digitos numericos
  - RG com 9 digitos numericos
  - idade minima de 16 anos
  - evita matricula duplicada do mesmo estudante no mesmo curso
- Filtros:
  - busca (`search`)
  - ordenacao (`ordering`)
  - paginacao por pagina
- Versao da API:
  - `v1` e `v2`
  - `v2` de estudantes adiciona campo `idade`
- Permissoes:
  - leitura publica e escrita apenas autenticado
- Limite de requisicoes:
  - usuario autenticado: 100/dia
  - anonimo: 30/dia
- Documentacao:
  - schema em `/api/schema/`
- Frontend simples:
  - pagina em `/` consumindo API com `fetch`
- Deploy simples:
  - `Procfile` incluso

## Como executar

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Rotas principais

- `GET/POST /api/v1/estudantes/`
- `GET/POST /api/v1/cursos/`
- `GET/POST /api/v1/matriculas/`
- `GET /api/v1/estudantes/{id}/matriculas/`
- `GET /api/v1/cursos/{id}/matriculas/`
- `GET/POST /api/v2/estudantes/`
- `GET /api/schema/`

## Exemplos de query params

- busca: `/api/v1/estudantes/?search=maria`
- ordenacao: `/api/v1/cursos/?ordering=descricao`
- paginacao: `/api/v1/matriculas/?page=2`
