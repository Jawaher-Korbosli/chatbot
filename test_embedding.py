from rag.embeddings import generate_embedding

text = "Python est un langage de programmation."

embedding = generate_embedding(text)

print("Embedding généré :")
print(embedding)

print("Nombre de dimensions :", len(embedding))