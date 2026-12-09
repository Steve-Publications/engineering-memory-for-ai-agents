-- Chapter 11 | Access Control and Tenant Isolation | sql | source.md line 2738
-- Safe: tenant filtering at database level
-- plainto_tsquery accepts any raw user text (to_tsquery parses tsquery
-- operators like & and parens and raises syntax errors on malformed input)
SELECT * FROM memories
WHERE tenant_id = $1
AND search_vector @@ plainto_tsquery('english', $2)
AND is_active = TRUE;

-- Dangerous: application-level filtering after unscoped query
SELECT * FROM memories WHERE search_vector @@ plainto_tsquery('english', $1);  -- No tenant filter!
