-- Chapter 04 | Designing a Memory Schema | sql | source.md line 524
CREATE TABLE entities (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL,           -- 'person', 'project', 'service', 'technology', etc.
    attributes JSONB,             -- Flexible entity-specific attributes
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE memory_entity_links (
    memory_id TEXT REFERENCES memories(id),
    entity_id TEXT REFERENCES entities(id),
    relation_type TEXT,           -- 'mentions', 'about', 'owned_by', 'depends_on'
    PRIMARY KEY (memory_id, entity_id)
);
