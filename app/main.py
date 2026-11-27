from fastapi import FastAPI
from app.api.chat import router

app = FastAPI(title="Chatbot API")

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Chatbot API is running"}