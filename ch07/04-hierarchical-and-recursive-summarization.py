# Chapter 07 | Hierarchical and Recursive Summarization | python | source.md line 1771
def summarize_session(messages, max_tokens=500):
    """Generate a structured summary of a conversation session."""
    prompt = f"""
Summarize the following conversation in a structured format.
Focus on: decisions made, facts learned, action items, user preferences stated.
Be concise but preserve specific details (names, versions, dates).

Conversation:
{format_messages(messages)}

Summary (max {max_tokens} tokens):
"""
    return call_llm(prompt)
