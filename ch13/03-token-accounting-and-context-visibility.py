# Chapter 13 | Token Accounting and Context Visibility | python | source.md line 3271
def inspect_context(prompt, retrieved_memories):
    """Print a breakdown of context composition."""
    sections = {
        "system_prompt": count_tokens(prompt.system),
        "conversation_history": count_tokens(prompt.history),
        "retrieved_memories": count_tokens(prompt.memories),
        "tool_definitions": count_tokens(prompt.tools),
        "user_input": count_tokens(prompt.user_input),
    }
    total = sum(sections.values())
    
    print(f"Context breakdown (total: {total} tokens):")
    for section, tokens in sections.items():
        pct = tokens / total * 100
        print(f"  {section}: {tokens} tokens ({pct:.1f}%)")
    
    if sections["retrieved_memories"] > max_memory_tokens:
        print(f"WARNING: Memory section exceeds budget ({sections['retrieved_memories']} > {max_memory_tokens})")
