# GoTime API

API REST da aplicação [GoTime](https://github.com/xSkillzPTx/GoTime), uma agenda Android com
agendas partilhadas e avisos de saída baseados na localização.

Trabalho prático de **Desenvolvimento de Aplicações Móveis**, Licenciatura em
Engenharia Informática da Universidade Politécnica de Tomar, ano letivo 2026/27.

## Autores

| Nº    | Nome         |
|-------|--------------|
| 26165 | Igor Fonseca |
| 27502 | Afonso Viana |

## Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/): framework web
- [Uvicorn](https://www.uvicorn.org/): servidor ASGI

## Como executar

Requisitos: Python 3 (testado com 3.15).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
fastapi dev app/main.py
```

O servidor fica disponível em `http://localhost:8000`.

## Documentação

Com o servidor a correr, a documentação interativa de todos os endpoints está em
`http://localhost:8000/docs`, onde também dá para testá-los.

## Endpoints

| Método | Caminho   | Descrição                      |
|--------|-----------|--------------------------------|
| GET    | `/health` | Verifica se o servidor responde |
