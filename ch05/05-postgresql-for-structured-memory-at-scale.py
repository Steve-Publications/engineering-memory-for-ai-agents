# Chapter 05 | PostgreSQL for Structured Memory at Scale | python | source.md line 1104
import psycopg
from psycopg import sql

def semantic_search(conn, query_embedding, user_id=None, limit=10):
    """Search memories by vector similarity."""
    with conn.cursor() as cur:
        query = """
            SELECT id, content, type, confidence, importance,
                   1 - (embedding <=> %s::vector) as similarity
            FROM memories
            WHERE is_active = TRUE
        """
        params = [query_embedding]
        
        if user_id:
            query += " AND user_id = %s"
            params.append(user_id)
        
        # The query vector appears once in the SELECT and once in the ORDER BY,
        # so it must be bound twice; pgvector's planner handles this efficiently
        query += " ORDER BY embedding <=> %s::vector LIMIT %s"
        params.append(query_embedding)
        params.append(limit)
        
        cur.execute(query, params)
        return cur.fetchall()
