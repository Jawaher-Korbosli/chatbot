from fastapi import FastAPI
from app.routes.chat import router as chat_router

app = FastAPI(title="Chatbot API",
              description="My JIJI chatbot using Python and FastAPI",
            version="1.0.0")

app.include_router(chat_router)

@app.get("/")
async def root():
    return {"message": "Welcome to my JIJI chatbot API"}