-- Chapter 10 | Concurrency, Race Conditions and Consistency | sql | source.md line 2635
UPDATE memories
SET content = ?, updated_at = CURRENT_TIMESTAMP, version = version + 1
WHERE id = ? AND version = ?;  -- Fails silently if version changed
