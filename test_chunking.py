from rag.chunking import split_text

text = "ABCDEFGHIJKLMNO"

chunks = split_text(
    text=text,
    chunk_size=5,
    overlap=2
)

for index, chunk in enumerate(chunks):
    print(f"Chunk {index + 1}: {chunk}")