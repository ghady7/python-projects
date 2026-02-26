from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def index():
    return{"status":"to do app is running"}