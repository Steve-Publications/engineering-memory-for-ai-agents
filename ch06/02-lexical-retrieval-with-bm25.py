# Chapter 06 | Lexical Retrieval with BM25 | python | source.md line 1288
from rank_bm25 import BM25Okapi

# Tokenize documents into lists of terms
documents = [
    "User prefers Python for data processing tasks",
    "Production database is PostgreSQL 15",
    "API timeout configured to 30 seconds"
]
tokenized_docs = [doc.lower().split() for doc in documents]

# Build the BM25 index
bm25 = BM25Okapi(tokenized_docs)

# Search
query = "Python data processing".lower().split()
scores = bm25.get_scores(query)
top_idx = scores.argmax()
print(f"Best match: {documents[top_idx]} (score: {scores[top_idx]:.4f})")
