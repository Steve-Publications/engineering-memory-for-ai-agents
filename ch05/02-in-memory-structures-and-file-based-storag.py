# Chapter 05 | In-Memory Structures and File-Based Storage | python | source.md line 824
import json
import os
from pathlib import Path

class JsonFileStore(InMemoryStore):
    def __init__(self, path="memories.json"):
        super().__init__()
        self.path = Path(path)
        self._load()
    
    def _load(self):
        if self.path.exists():
            with open(self.path, "r") as f:
                self.memories = json.load(f)
    
    def _save(self):
        with open(self.path, "w") as f:
            json.dump(self.memories, f, indent=2)
    
    def add(self, **kwargs):
        memory = super().add(**kwargs)
        self._save()
        return memory
    
    def delete(self, memory_id):
        if memory_id in self.memories:
            del self.memories[memory_id]
            self._save()
