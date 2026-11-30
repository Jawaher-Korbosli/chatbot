import os

from openai import AsyncOpenAI
from dotenv import load_dotenv
from ollama import AsyncClient

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
clientOllama = AsyncClient(
    host="http://localhost:11434"
)

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
MODEL_OLLAMA = "qwen3.5:4b"


async def generate_response_ollama(message: str) -> str:

    response_ollama = await clientOllama.chat(
        model=MODEL_OLLAMA,
        messages=[
            {
                "role": "system",
                "content": """
                    Tu es un assistant IA professionnel.
                    Tu réponds en français.
                    Tu donnes des réponses claires
                    et pédagogiques.
                """
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return response_ollama.message.content

async def generate_response(message: str) -> str:

    response = await client.responses.create(
        model=MODEL,

        instructions="""
        Tu es un assistant IA professionnel.
        Tu réponds de manière claire, précise et pédagogique.
        Tu utilises le français par défaut.
        """,

        input=message
    )

    return response.output_text