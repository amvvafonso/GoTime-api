import hashlib
import os
import uuid

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="GoTime API")


@app.get("/")
def health():
    return {"estado": "ok"}


@app.post("/login")
def login(email, password):
    if email is None or password is None:
        return {"success": False, "response": "É obrigatório fornecer Credenciais"}
    with psycopg.connect(DATABASE_URL) as con:
        result = con.execute(
            "SELECT user_id FROM utilizadores where email=%s and password=%s",
            [email, hashlib.sha256(password.encode("utf-8")).hexdigest()],
        ).fetchone()
        if result is None:
            return {"success": False, "response": "Credenciais erradas"}
        token = uuid.uuid1()
        con.execute(
            "insert into sessions (session_id, user_id, token) values (%s, %s, %s)",
            [uuid.uuid1().hex, result[0], token.hex],
        )
        return {"success": True, "token": token.hex}


@app.post("/register")
def register(email, password):
    if email is None or password is None:
        return {"success": False, "response": "É obrigatório fornecer Credenciais"}

    with psycopg.connect(DATABASE_URL) as con:
        existente = con.execute(
            "SELECT user_id from utilizadores where email=%s", [email]
        ).fetchone()
        if existente is not None:
            return {"success": False, "response": "Utilizador ja criado"}

        con.execute(
            "INSERT INTO utilizadores (email, password) values (%s, %s)",
            [email, hashlib.sha256(password.encode("utf-8")).hexdigest()],
        )
        return {"success": True}
