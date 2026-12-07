from fastapi import FastAPI

app = FastAPI(title="GoTime API")
@app.get("/health")
def health():
    return {"estado":"ok"}
