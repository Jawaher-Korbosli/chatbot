
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(name="reglement_interne")

# Nombre de documents
print("Nombre de documents :", collection.count())

# Consulter les documents enregistrés
results = collection.get(
    include=["documents", "metadatas"]
)

for i in range(len(results["ids"])):
    print("\nID :", results["ids"][i])
    print("Document :", results["documents"][i])
    print("Metadata :", results["metadatas"][i])
