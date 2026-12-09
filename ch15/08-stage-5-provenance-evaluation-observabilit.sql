-- Chapter 15 | Stage 5: Provenance, Evaluation, Observability and Security | sql | source.md line 4234
ALTER TABLE memories_vector ADD COLUMN source_type VARCHAR(50);
ALTER TABLE memories_vector ADD COLUMN source_session UUID;
ALTER TABLE memories_vector ADD COLUMN source_excerpt TEXT;  -- Original text
ALTER TABLE memories_vector ADD COLUMN extraction_method VARCHAR(50);
ALTER TABLE memories_vector ADD COLUMN provenance_chain JSONB;  -- For derived memories
