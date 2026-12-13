from fastapi import FastAPI
import psycopg2
import uuid
import hashlib

app = FastAPI(title="GoTime API")

con = psycopg2.connect(
    dbname="gotime",
    user="postgres",
    password="dam2026",
    host="176.79.176.185",
    port=5432,
)


@app.get("/")
def health():
    cursor = con.cursor()
    cursor.execute("SELECT version()")
    version = cursor.fetchone()
    print(version)
    cursor.close()
    con.close()
    return {"estado": "ok"}


@app.post("/login")
def login(email, password):
    if email is None or password is None:
        return {"success": False, "response": "É obrigatório fornecer Credenciais"}
    cursor = con.cursor()
    cursor.execute(
        "SELECT user_id FROM utilizadores where email=%s and password=%s",
        [email, hashlib.sha256(password.encode("utf-8")).hexdigest()],
    )
    result = cursor.fetchone()
    if result is None:
        return {"success": False, "response": "Credenciais erradas"}

    token = uuid.uuid1()
    cursor.execute(
        "insert into sessions (session_id, user_id, token) values (%s, %s, %s)",
        [uuid.uuid1().hex, result, token.hex],
    )
    con.commit()
    cursor.close()
    return {"success": True, "token": token}


@app.post("/register")
def register(email, password):
    if email is None or password is None:
        return {"success": False, "response": "É obrigatório fornecer Credenciais"}

    cursor = con.cursor()
    cursor.execute("SELECT user_id from utilizadores where email=%s", [email])
    if cursor.fetchone() is not None:
        return {"success": False, "response": "Utilizador ja criado"}

    cursor.execute(
        "INSERT INTO utilizadores (email, password) values (%s, %s)",
        [email, hashlib.sha256(password.encode("utf-8")).hexdigest()],
    )
    con.commit()
    cursor.close()
    return {"success": True}
