from loader import load_pdf
from chunker import chunk_text

def process_pdf(file_path: str) -> list[dict]:
    pdf = load_pdf(file_path)

    all_chunks = []
    chunk_id = 0
    for page in pdf:
        chunk = chunk_text(page["text"], 100, 20)
        for chunk_text_value in chunk:
            all_chunks.append({
                "id": chunk_id,
                "page": page["page"],
                "text": chunk_text_value
            })
            chunk_id = chunk_id + 1
    
    return all_chunks
