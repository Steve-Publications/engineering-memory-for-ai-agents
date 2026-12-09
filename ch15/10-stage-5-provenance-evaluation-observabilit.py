# Chapter 15 | Stage 5: Provenance, Evaluation, Observability and Security | python | source.md line 4278
import json
import logging

class JsonLineFormatter(logging.Formatter):
    """One JSON object per line (stdlib logging has no JSON formatter)."""
    def format(self, record):
        return record.getMessage()

class ObservabilityStore(HybridMemoryStore):
    def __init__(self, *args, log_path="memory_operations.log", **kwargs):
        super().__init__(*args, **kwargs)
        self.logger = logging.getLogger("memory")
        self.logger.setLevel(logging.INFO)  # default effective level is WARNING
        handler = logging.FileHandler(log_path)
        handler.setFormatter(JsonLineFormatter())
        self.logger.addHandler(handler)
    
    def log_event(self, event: dict):
        # Serialize explicitly: logging would otherwise stringify the dict
        # with Python repr (single quotes), producing invalid JSON lines.
        # default=str tolerates non-JSON values (UUIDs, datetimes) from rows.
        self.logger.info(json.dumps(event, default=str))
    
    def hybrid_search(self, query, user_id=None, limit=10):
        start_time = datetime.now(timezone.utc)
        
        results = super().hybrid_search(query, user_id, limit)
        
        latency_ms = (datetime.now(timezone.utc) - start_time).total_seconds() * 1000
        
        self.log_event({
            "event": "search",
            "query": query[:100],  # Truncate for log size
            "user_id": user_id,
            "results_count": len(results),
            "latency_ms": latency_ms,
            "top_result_ids": [r["id"] for r in results[:3]]
        })
        
        return results
