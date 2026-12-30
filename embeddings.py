import numpy as np 
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    if(a.shape != b.shape):
        raise ValueError("The two vectors should be of equal size ")

    mag_a = np.linalg.norm(a)
    mag_b = np.linalg.norm(b)

    if mag_a==0 or mag_b==0:
        return 0.0

    dot_product = np.dot(a, b)

    ans = dot_product/(mag_a*mag_b)

    return ans


assert np.isclose(cosine_similarity(
    np.array([1, 2]), np.array([2, 4])), 1.0)

assert np.isclose(cosine_similarity(
    np.array([1, 0]), np.array([0, 1])), 0.0)

assert np.isclose(cosine_similarity(
    np.array([1, 2]), np.array([-1, -2])), -1.0)

assert np.isclose(cosine_similarity(
    np.array([0, 0]), np.array([1, 2])), 0.0)


sentences = [
    "Machine learning uses data to learn patterns",
    "Computers learn from example",
    "I enjoy eating pizza",
    "Machine learning uses data to learn patterns"
]

encoded_sentences = model.encode(sentences)

print(encoded_sentences.shape)

query = "What is machine learning"
query_encoded = model.encode(query)

for val in encoded_sentences:
    i = 0
    score = cosine_similarity(np.array(query_encoded), np.array(val))
    print(f"The score of sentence {sentences[i]} with query {query} is {score}")
    i+=1
