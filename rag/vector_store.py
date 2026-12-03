import chromadb
from rag.embeddings import generate_embedding

# Création d'un client ChromaDB persistant
client = chromadb.PersistentClient(path="./chroma_db")

# Création ou récupération d'une collection
collection = client.get_or_create_collection(
    name="reglement_interne"
)

def add_chunks(chunks: list[str], embeddings: list[list[float]]) -> None:

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    metadatas = [
        {
            "source": "reglement.pdf",
            "chunk_id": i
        }
        for i in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )



def search_chunks(question: str, n_results: int = 3) -> list[str]:

    # Transformer la question en embedding
    question_embedding = generate_embedding(question)

    # Rechercher les chunks les plus similaires
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=n_results
    )

    # Récupérer les textes correspondants
    return results["documents"][0]
