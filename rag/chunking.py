
def split_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size doit être positif")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap doit être positif et inférieur à chunk_size"
        )

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks
