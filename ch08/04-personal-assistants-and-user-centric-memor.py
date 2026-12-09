# Chapter 08 | Personal Assistants and User-Centric Memory | python | source.md line 2102
def user_memory_dashboard(user_id):
    """Return a digest of what the assistant remembers about a user."""
    preferences = get_memories(user_id, type="preference")
    goals = get_memories(user_id, type="goal")
    recent_events = get_memories(user_id, type="episodic", limit_days=30)
    
    return {
        "preferences": [m.content for m in preferences],
        "active_goals": [m.content for m in goals if m.status == "active"],
        "recent_context": summarize_events(recent_events)
    }
