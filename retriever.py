import string

#used to replace puntuation with whitespaces later    
translator = str.maketrans(string.punctuation, " " * len(string.punctuation))

def keyword_score(query: str, text: str) -> int:
    query = query.lower()
    text = text.lower()

    query = query.translate(translator)
    text = text.translate(translator)

    query_split = query.split()
    text_split = text.split()

    query_set = set(query_split)
    text_set = set(text_split)

    intersection = query_set & text_set

    return len(intersection)


assert keyword_score("machine learning", "machine learning is useful") == 2
assert keyword_score("machine learning", "deep learning is powerful") == 1
assert keyword_score("machine learning", "python is useful") == 0
assert keyword_score("learning", "Learning is learning") == 1
assert keyword_score("", "Machine learning") == 0
assert keyword_score("machine learning", "Machine learning.") == 2
assert keyword_score("machine learning", "machine-learning") == 2

def retrieve_keyword(query: str, chunks: list, k: int = 3) -> list:
    if k<0:
        raise ValueError("k should not be less than 0")

    retrieved_values = []
    for chunk in chunks:
        chunk_copy = chunk.copy()
        score = keyword_score(query, chunk["text"])
        if(score == 0):
            continue
        else:
            chunk_copy["keyword_score"] = score
            retrieved_values.append(chunk_copy)
    
    if k>len(retrieved_values):
        k = len(retrieved_values)
    sorted_values = sorted(retrieved_values, key=lambda x: x["keyword_score"], reverse=True)

    return sorted_values[:k]

if __name__ == "__main__":
    chunks = [
        {"id": 0, "page": 1, "text": "Machine learning uses data"},
        {"id": 1, "page": 2, "text": "Python is a programming language"},
        {"id": 2, "page": 3, "text": "Deep learning uses neural networks"}
    ]

    print(retrieve_keyword("machine learning",chunks, 2))