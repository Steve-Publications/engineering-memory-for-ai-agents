-- Chapter 04 | Designing a Memory Schema | sql | source.md line 491
CREATE TABLE memories (
    id TEXT PRIMARY KEY,              -- Unique identifier (UUID recommended)
    type TEXT NOT NULL,               -- 'semantic', 'episodic', 'procedural', 'entity', 'user_preference'
    content TEXT NOT NULL,            -- The memory text (fact statement, event summary, etc.)
    user_id TEXT,                     -- Associated user (NULL for system-wide memories)
    agent_id TEXT,                    -- Which agent created this memory
    session_id TEXT,                  -- Conversation session where it originated
    source_type TEXT,                 -- 'user_statement', 'agent_inference', 'tool_output', 'explicit_request'
    source_excerpt TEXT,              -- Original text from which this was extracted (for provenance)
    entities TEXT[],                  -- Array of entity identifiers mentioned
    topics TEXT[],                    -- Topic tags for filtering
    confidence REAL DEFAULT 0.5,      -- Confidence score 0.0 to 1.0
    importance REAL DEFAULT 0.5,      -- Importance score 0.0 to 1.0
    created_at TIMESTAMP NOT NULL,    -- When the memory was created
    updated_at TIMESTAMP,             -- Last modification time
    expires_at TIMESTAMP,             -- Optional expiration time
    is_active BOOLEAN DEFAULT TRUE    -- Soft delete flag
);
