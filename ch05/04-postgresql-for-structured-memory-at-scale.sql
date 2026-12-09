-- Chapter 05 | PostgreSQL for Structured Memory at Scale | sql | source.md line 1043
-- Enable the pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Main memories table with embedding support
CREATE TABLE memories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    type VARCHAR(50) NOT NULL,
    content TEXT NOT NULL,
    user_id UUID,
    agent_id UUID,
    source_type VARCHAR(50),
    entities TEXT[],           -- Array of entity identifiers
    topics TEXT[],             -- Topic tags
    embedding vector(1536),    -- 1536-dimensional embedding (text-embedding-3-small)
    confidence REAL DEFAULT 0.5,
    importance REAL DEFAULT 0.5,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ,
    expires_at TIMESTAMPTZ,
    is_active BOOLEAN DEFAULT TRUE
);

-- Full-text search index using PostgreSQL's built-in tsvector.
-- array_to_string is STABLE, which generated columns forbid, so tags are
-- converted through an IMMUTABLE helper instead.
CREATE FUNCTION tags_to_tsvector(tags TEXT[]) RETURNS tsvector
LANGUAGE sql IMMUTABLE PARALLEL SAFE AS $$
    SELECT coalesce(string_agg(to_tsvector('english', t)::text, ' '), '')::tsvector
    FROM unnest(coalesce(tags, ARRAY[]::text[])) AS t
$$;

ALTER TABLE memories ADD COLUMN search_vector TSVECTOR GENERATED ALWAYS AS (
    setweight(to_tsvector('english', coalesce(content, '')), 'A') ||
    setweight(tags_to_tsvector(topics), 'B')
) STORED;

-- HNSW index for vector similarity search
CREATE INDEX idx_memories_embedding_hnsw ON memories
    USING hnsw (embedding vector_cosine_ops)
    WITH (m = 16, ef_construction = 64);

-- GiST index for full-text search
CREATE INDEX idx_memories_search_vector ON memories USING GIN(search_vector);

-- Standard indexes for common filters
CREATE INDEX idx_memories_user_active ON memories(user_id) WHERE is_active = TRUE;
CREATE INDEX idx_memories_type ON memories(type);
CREATE INDEX idx_memories_created ON memories(created_at DESC);
