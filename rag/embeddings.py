from ollama import Client

client = Client(host="http://localhost:11434")

MODEL = "nomic-embed-text"


def generate_embedding(text: str) -> list[float]:

    response = client.embed(
        model=MODEL,
        input=text
    )

    return response["embeddings"][0]