
from rag.document_loader import extract_text_from_pdf
from rag.chunking import split_text
from rag.embeddings import generate_embedding
from rag.vector_store import add_chunks, collection


PDF_PATH = "documents/reglement.pdf"


# 1. Extraire le texte du PDF
text = extract_text_from_pdf(PDF_PATH)

print("Nombre de caractères :", len(text))


# 2. Découper le texte
chunks = split_text(
    text=text,
    chunk_size=500,
    overlap=100
)

print("Nombre de chunks :", len(chunks))


# 3. Générer les embeddings
embeddings = []

for chunk in chunks:
    embedding = generate_embedding(chunk)
    embeddings.append(embedding)

add_chunks(chunks, embeddings)

print("Nombre de documents enregistrés :", collection.count())
