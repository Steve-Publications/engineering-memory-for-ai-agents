# Chapter 11 | Access Control and Tenant Isolation | python | source.md line 2764
def can_access_memory(memory, requester):
    """Check if requester can access a memory based on scope and roles."""
    if requester.is_admin:
        return True
    
    if memory.scope == "user":
        return memory.user_id == requester.user_id
    
    if memory.scope == "project":
        return requester.projects and memory.project_id in requester.projects
    
    if memory.scope == "agent_private":
        return requester.agent_id == memory.agent_id
    
    # Global scope is readable by all authenticated users in the tenant
    if memory.scope == "global":
        return requester.tenant_id == memory.tenant_id
    
    return False
