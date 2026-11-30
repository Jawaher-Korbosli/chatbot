from fastapi import APIRouter, HTTPException

from openai import OpenAIError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import generate_response
from app.services.llm_service import generate_response_ollama

router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        response = await generate_response(
            request.message
        )

        return ChatResponse(
            response=response
        )

    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="Erreur lors de la communication avec le service IA."
        )

@router.post("/chatOllama", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        response = await generate_response_ollama(
            request.message
        )

        return ChatResponse(
            response=response
        )

    except OpenAIError:
        raise HTTPException(
            status_code=502,
            detail="Erreur lors de la communication avec le service IA."
        )