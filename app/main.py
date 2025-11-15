from fastapi import FastAPI
app = FastAPI(title="Local LLM API")

@app.get("/")
def home(): return {"status": "ok"}

# Error handling refactor
