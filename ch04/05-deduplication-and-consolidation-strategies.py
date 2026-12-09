# Chapter 04 | Deduplication and Consolidation Strategies | python | source.md line 652
import hashlib

def content_hash(text: str) -> str:
    normalized = text.lower().strip()
    return hashlib.sha256(normalized.encode()).hexdigest()
