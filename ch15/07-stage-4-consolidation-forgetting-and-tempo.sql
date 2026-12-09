-- Chapter 15 | Stage 4: Consolidation, Forgetting and Temporal Reasoning | sql | source.md line 4187
CREATE TABLE memory_versions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    memory_id UUID REFERENCES memories_vector(id),
    content TEXT NOT NULL,
    confidence REAL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    superseded_by UUID,  -- Points to newer version
    change_reason TEXT
);

-- Trigger to create version on update
CREATE OR REPLACE FUNCTION version_memory_on_update()
RETURNS TRIGGER AS $$
DECLARE
    new_version_id UUID := gen_random_uuid();
BEGIN
    IF OLD.content IS DISTINCT FROM NEW.content THEN
        -- Prior unsuperseded snapshots are replaced by the one being archived now
        UPDATE memory_versions
        SET superseded_by = new_version_id
        WHERE memory_id = OLD.id AND superseded_by IS NULL;

        INSERT INTO memory_versions (id, memory_id, content, confidence)
        VALUES (new_version_id, OLD.id, OLD.content, OLD.confidence);
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER memories_version_trigger
AFTER UPDATE ON memories_vector
FOR EACH ROW EXECUTE FUNCTION version_memory_on_update();
