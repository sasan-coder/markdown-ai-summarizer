from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/summarize")
def summarize():
    return {"summary": "Example summary"}
