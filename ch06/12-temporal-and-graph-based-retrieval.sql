-- Chapter 06 | Temporal and Graph-Based Retrieval | sql | source.md line 1564
-- Memories from the last 7 days about a topic
SELECT * FROM memories
WHERE search_vector @@ to_tsquery('english', 'deployment')
AND created_at >= NOW() - INTERVAL '7 days'
AND is_active = TRUE
ORDER BY created_at DESC;

-- How understanding of a fact changed over time
SELECT mv.content, mv.created_at
FROM memory_versions mv
WHERE mv.memory_id = 'specific-memory-id'
ORDER BY mv.created_at;
