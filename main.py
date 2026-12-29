from loader import load_pdf
from chunker import chunk_text
from pipeline import process_pdf
from retriever import retrieve_keyword

documents = "data/Machine Learning as per guidelines.pdf"

chunks = process_pdf(documents)
# print(chunks[0])
# print(chunks[1])
# print("Total chunks:", len(chunks))

query = "How can a system acquire knowledge without explicit instructions?"

print(retrieve_keyword(query, chunks, 3))