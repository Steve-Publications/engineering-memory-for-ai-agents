# Chapter 05 | In-Memory Structures and File-Based Storage | python | source.md line 787
from datetime import datetime, timezone
import uuid

class InMemoryStore:
    def __init__(self):
        self.memories = {}  # id -> memory record
    
    def add(self, content, user_id=None, type="semantic"):
        memory = {
            "id": str(uuid.uuid4()),
            "content": content,
            "user_id": user_id,
            "type": type,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "confidence": 0.7,
            "importance": 0.5
        }
        self.memories[memory["id"]] = memory
        return memory
    
    def get_all(self, user_id=None):
        if user_id is None:
            return list(self.memories.values())
        return [m for m in self.memories.values() if m.get("user_id") == user_id]
    
    def search_keyword(self, query, user_id=None):
        """Simple substring search."""
        results = self.get_all(user_id)
        query_lower = query.lower()
        return [m for m in results if query_lower in m["content"].lower()]
