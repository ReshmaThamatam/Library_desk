from fastapi import FastAPI

app = FastAPI(title="Library_Desk", version="1.0.0")


@app.get("/health")
def health():
    return {"status":"OK"}
