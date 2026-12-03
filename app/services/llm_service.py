import os

from openai import AsyncOpenAI
from dotenv import load_dotenv
from ollama import AsyncClient
from rag.vector_store import search_chunks

load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
clientOllama = AsyncClient(
    host="http://localhost:11434"
)

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
MODEL_OLLAMA = "qwen3.5:4b"
MODEL_OLLAMA = "qwen3.5:2b"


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



async def generate_rag_response(question: str) -> str:

    # 1. Rechercher les passages pertinents
    chunks = search_chunks(question, n_results=3)

    # 2. Construire le contexte
    context = "\n\n".join(chunks)

    # 3. Préparer les instructions pour Qwen
    system_prompt = f"""
    Tu es un assistant spécialisé dans le règlement interne
    de l'entreprise.

    Réponds à la question uniquement à partir du contexte fourni.
    Si le contexte ne contient pas la réponse, indique que
    l'information n'est pas disponible dans le règlement fourni.

    Contexte :
    {context}
    """

    # 4. Envoyer la question et le contexte à Qwen
    response = await clientOllama.chat(
        model=MODEL_OLLAMA,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.message.content