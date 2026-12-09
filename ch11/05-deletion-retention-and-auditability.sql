-- Chapter 11 | Deletion, Retention and Auditability | sql | source.md line 2932
-- Delete all memories for a user (GDPR right to erasure).
-- Version history must go first: after the memories are gone, the
-- subquery below can no longer find their ids. memory_versions.memory_id
-- must use the same type as memories.id (TEXT or UUID).
DELETE FROM memory_versions WHERE memory_id IN (SELECT id FROM memories WHERE user_id = $1);
DELETE FROM memories WHERE user_id = $1;
-- Also delete derived memories that reference this user
UPDATE memories SET content = REPLACE(content, 'User X', '[REDACTED]')
WHERE content LIKE '%User X%' AND user_id IS NULL;
