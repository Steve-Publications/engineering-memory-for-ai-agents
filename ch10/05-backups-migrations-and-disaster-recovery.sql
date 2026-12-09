-- Chapter 10 | Backups, Migrations and Disaster Recovery | sql | source.md line 2686
-- Example migration: adding a new column with default values
ALTER TABLE memories ADD COLUMN IF NOT EXISTS provenance_source TEXT DEFAULT 'unknown';

-- Backfill existing records
UPDATE memories
SET provenance_source = source_type
WHERE provenance_source = 'unknown';
