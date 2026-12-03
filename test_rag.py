import asyncio
from app.services.llm_service import generate_rag_response

async def main():
    question = "Est-ce qu'un salarié peut quitter son poste sans autorisation ?"

    response = await generate_rag_response(question)

    print("\nQuestion :", question)
    print("\nRéponse du chatbot :")
    print(response)

if __name__ == "__main__":
    asyncio.run(main())
