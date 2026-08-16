from fastapi import FastAPI

app = FastAPI(title="CareerGPT")


@app.get("/")
def root():
    return {"message": "CareerGPT Backend Running"}