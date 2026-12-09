# Chapter 15 | Stage 3: Lexical and Semantic Retrieval with Hybrid Ranking | python | source.md line 3911
import psycopg
from psycopg.rows import dict_row
import numpy as np

class HybridMemoryStore(PersistentMemoryStore):
    def __init__(self, db_url, embedding_model):
        super().__init__(db_path=":memory:")  # base-class SQLite kept in memory; PG connection below
        self.conn = psycopg.connect(db_url, row_factory=dict_row)
        self.embedding_model = embedding_model
        self._setup_vector_tables()
    
    def _setup_vector_tables(self):
        with self.conn.cursor() as cur:
            cur.execute("CREATE EXTENSION IF NOT EXISTS vector;")
            
            cur.execute("""
                CREATE TABLE IF NOT EXISTS memories_vector (
                    id UUID PRIMARY KEY,
                    type VARCHAR(50),
                    content TEXT,
                    user_id UUID,
                    embedding vector(1536),
                    confidence REAL,
                    created_at TIMESTAMPTZ,
                    updated_at TIMESTAMPTZ,
                    is_active BOOLEAN DEFAULT TRUE
                )
            """)
            
            cur.execute("""
                CREATE INDEX IF NOT EXISTS idx_mem_embedding 
                ON memories_vector USING hnsw (embedding vector_cosine_ops)
                WITH (m = 16, ef_construction = 64);
            """)
            
            cur.execute("""
                CREATE INDEX IF NOT EXISTS idx_mem_search 
                ON memories_vector USING GIN(
                    to_tsvector('english', content)
                );
            """)
        
        self.conn.commit()
    
    def store_with_embedding(self, content, user_id=None, type="semantic", confidence=0.7):
        memory_id = str(uuid.uuid4())
        embedding = self.embedding_model.encode(content).tolist()
        now = datetime.now(timezone.utc)
        
        with self.conn.cursor() as cur:
            cur.execute("""
                INSERT INTO memories_vector 
                (id, type, content, user_id, embedding, confidence, created_at)
                VALUES (%s, %s, %s, %s, %s::vector, %s, %s)
            """, (memory_id, type, content, user_id, embedding, confidence, now))
        
        self.conn.commit()
        return memory_id
    
    def hybrid_search(self, query, user_id=None, limit=10):
        """Combine BM25 and vector search with RRF fusion."""
        query_embedding = self.embedding_model.encode(query).tolist()
        
        # BM25 results (via PostgreSQL full-text search)
        bm25_results = self._lexical_search(query, user_id, limit=20)
        
        # Vector similarity results
        vector_results = self._vector_search(query_embedding, user_id, limit=20)
        
        # RRF fusion
        fused_scores = reciprocal_rank_fusion([
            [r["id"] for r in bm25_results],
            [r["id"] for r in vector_results]
        ], k=60)
        
        # Build result map
        all_results = {}
        for r in bm25_results + vector_results:
            all_results[r["id"]] = r
        
        # Sort by fused score
        ranked = sorted(
            [(mid, score) for mid, score in fused_scores.items() if mid in all_results],
            key=lambda x: x[1],
            reverse=True
        )
        
        return [all_results[mid] for mid, score in ranked[:limit]]
    
    def _lexical_search(self, query, user_id=None, limit=20):
        with self.conn.cursor() as cur:
            # plainto_tsquery: safe for raw user query text (see Chapter 11)
            q = """
                SELECT id, content, type, confidence,
                       ts_rank(to_tsvector('english', content),
                               plainto_tsquery('english', %s)) as score
                FROM memories_vector
                WHERE to_tsvector('english', content) @@ plainto_tsquery('english', %s)
                AND is_active = TRUE
            """
            params = [query, query]
            
            if user_id:
                q += " AND user_id = %s"
                params.append(user_id)
            
            q += " ORDER BY score DESC LIMIT %s"
            params.append(limit)
            cur.execute(q, params)
            return [dict(row) for row in cur.fetchall()]
    
    def _vector_search(self, query_embedding, user_id=None, limit=20):
        with self.conn.cursor() as cur:
            q = """
                SELECT id, content, type, confidence,
                       1 - (embedding <=> %s::vector) as similarity
                FROM memories_vector
                WHERE is_active = TRUE
            """
            params = [query_embedding]
            
            if user_id:
                q += " AND user_id = %s"
                params.append(user_id)
            
            # The query vector is bound twice: once for the similarity
            # projection, once for the ORDER BY
            q += " ORDER BY embedding <=> %s::vector LIMIT %s"
            params.extend([query_embedding, limit])
            cur.execute(q, params)
            return [dict(row) for row in cur.fetchall()]

def reciprocal_rank_fusion(results_list, k=60):
    scores = {}
    for ranked in results_list:
        for rank, doc_id in enumerate(ranked, start=1):
            scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)
    return scores
