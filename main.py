from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def say_hi():
    return {"message": "Hi sandip how are you!"}
