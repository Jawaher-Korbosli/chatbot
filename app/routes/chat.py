from fastapi import APIRouter, HTTPException

from openai import OpenAIError
from ollama import ResponseError

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.llm_service import generate_response
from app.services.llm_service import generate_response_ollama
from app.services.llm_service import generate_rag_response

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
async def chat_ollama(request: ChatRequest):

    try:
        response = await generate_response_ollama(
            request.message
        )

        return ChatResponse(
            response=response
        )

    except ResponseError:
        raise HTTPException(
            status_code=502,
            detail="Erreur lors de la communication avec Ollama."
        )


@router.post("/chatRag", response_model=ChatResponse)
async def chat_rag(request: ChatRequest):

    try:
        response = await generate_rag_response(
            request.message
        )

        return ChatResponse(
            response=response
        )

    except ResponseError:
        raise HTTPException(
            status_code=502,
            detail="Erreur lors de la communication avec Ollama."
        )