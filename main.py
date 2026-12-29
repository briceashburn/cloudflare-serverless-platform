from fastapi import FastAPI

app = FastAPI(title="Hello World API")


@app.get("/")
def hello():
    return {"message": "Hello, world!"}


@app.get("/health")
def health():
    return {"status": "healthy"}
