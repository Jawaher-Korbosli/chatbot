from rag.vector_store import search_chunks

question = "Quelles sont les règles concernant les absences des salariés ?"

results = search_chunks(question)

for index, chunk in enumerate(results, start=1):
    print(f"\n--- Résultat {index} ---")
    print(chunk)