-- Chapter 04 | Temporal Versioning and History Tracking | sql | source.md line 692
CREATE TABLE memory_versions (
    id TEXT PRIMARY KEY,
    memory_id TEXT NOT NULL,        -- References the current canonical memory
    content TEXT NOT NULL,          -- Content at this version
    confidence REAL,
    created_at TIMESTAMP NOT NULL,  -- When this version was created
    superseded_by TEXT,             -- ID of the version that replaced it (NULL for current)
    change_reason TEXT              -- Why this version was updated
);
