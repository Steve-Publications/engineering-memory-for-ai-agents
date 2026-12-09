-- Chapter 07 | Memory Scopes, Namespaces and Isolation | sql | source.md line 1828
-- Query respecting user scope (current_user_id is a bound parameter)
SELECT * FROM memories
WHERE ((scope = 'global') OR (scope = 'user' AND user_id = current_user_id))
AND search_vector @@ to_tsquery('english', 'deployment')
AND is_active = TRUE;
