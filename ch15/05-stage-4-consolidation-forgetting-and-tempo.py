# Chapter 15 | Stage 4: Consolidation, Forgetting and Temporal Reasoning | python | source.md line 4113
def consolidate_memories(self, user_id=None, max_batches=10):
    """Find and merge related memories into more comprehensive records."""
    for _ in range(max_batches):
        # Find clusters of similar memories
        candidates = self.find_memory_clusters(user_id, min_similarity=0.85, min_count=2)
        
        if not candidates:
            break
        
        # Use LLM to generate consolidated memory
        contents = [m["content"] for m in candidates]
        consolidated = self.generate_consolidation(contents)
        
        if consolidated:
            # Store consolidated memory with higher confidence
            new_id = self.store_with_embedding(
                content=consolidated["content"],
                user_id=user_id,
                type=candidates[0]["type"],
                confidence=min(m["confidence"] for m in candidates) + 0.1
            )
            
            # Mark originals as superseded (soft delete or flag)
            self.conn.execute("""
                UPDATE memories_vector
                SET is_active = FALSE
                WHERE id = ANY(%s::uuid[])
            """, ([m["id"] for m in candidates],))
            self.conn.commit()

def generate_consolidation(self, contents):
    prompt = f"""
Consolidate these related facts into a single comprehensive statement.
Preserve all specific details. If they conflict, note the conflict.

Facts:
{chr(10).join(f"- {c}" for c in contents)}

Consolidated:
"""
    return {"content": call_llm(prompt, temperature=0).strip()}
