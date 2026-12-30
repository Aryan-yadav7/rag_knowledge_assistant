def chunk_text(text, chunk_size=200, overlap=40):
    if chunk_size<=0:
        raise ValueError("Chunk size can not be 0 or less than zero")
        
    elif overlap<0 or overlap>= chunk_size:
        raise ValueError("Overlap should atleast be zero and less than chunk size")

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = words[start:end]

        chunks.append(" ".join(chunk))

        start += chunk_size - overlap

        if end >= len(words):
            break

    return chunks

assert chunk_text("", 3, 1) == []

assert chunk_text("one two", 3, 1) == [
    "one two"
]

assert chunk_text("one two three four five", 3, 1) == [
    "one two three",
    "three four five"
]

assert chunk_text("one two three four five six", 3, 1) == [
    "one two three",
    "three four five",
    "five six"
]

assert chunk_text("one two three four", 2, 0) == [
    "one two",
    "three four"
]