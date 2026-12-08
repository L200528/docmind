from fastapi import FastAPI

app = FastAPI(title="DocMind")

@app.get("/health")
def health():
    return {"status": "ok"}