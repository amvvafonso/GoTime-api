import hashlib
import os
import uuid

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, Header
from pydantic import BaseModel

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="GoTime API")


class Credenciais(BaseModel):
    email: str
    password: str


@app.get("/health")
def health():
    return {"estado": "ok"}


@app.post("/auth/login")
def login(dados: Credenciais):
    with psycopg.connect(DATABASE_URL) as con:
        result = con.execute(
            "SELECT user_id FROM utilizadores where email=%s and password=%s",
            [dados.email, hashlib.sha256(dados.password.encode("utf-8")).hexdigest()],
        ).fetchone()
        if result is None:
            return {"success": False, "response": "Credenciais erradas"}
        token = uuid.uuid1()
        con.execute(
            "insert into sessions (session_id, user_id, token) values (%s, %s, %s)",
            [uuid.uuid1().hex, result[0], token.hex],
        )
        return {"success": True, "token": token.hex, "user": {"userId":result[0], "email": dados.email}}


@app.post("/auth/register")
def register(dados: Credenciais):

    with psycopg.connect(DATABASE_URL) as con:
        existente = con.execute(
            "SELECT user_id from utilizadores where email=%s", [dados.email]
        ).fetchone()
        if existente is not None:
            return {"success": False, "response": "Utilizador ja criado"}

        con.execute(
            "INSERT INTO utilizadores (email, password) values (%s, %s)",
            [dados.email, hashlib.sha256(dados.password.encode("utf-8")).hexdigest()],
        )
        return {"success": True}

@app.get("/auth/verify")
def verify(authorization: str = Header()):
    # o header chega com "Bearer <token>"; fica só com o token
    token = authorization.removeprefix("Bearer ")

    with psycopg.connect(DATABASE_URL) as con:
        resultado = con.execute(
            """SELECT u.user_id, u.email
            from sessions s join utilizadores u on u.user_id = s.user_id
            where s.token = %s AND s.expires_at > now()""",
            [token],
        ).fetchone()
        if resultado is None:
            return {"success": False, "response": "Sessão inválida"}
        return {"success":True, "user" : {"userId":resultado[0], "email": resultado[1]}}
