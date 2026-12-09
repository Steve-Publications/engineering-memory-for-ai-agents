# Chapter 07 | Token Budgets and Context Constraints | python | source.md line 1636
import tiktoken  # For OpenAI models

def count_tokens(text, model="gpt-4o"):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

def compress_context(full_prompt, target_tokens):
    """Naive compression: drop whole lines from the middle until under budget."""
    lines = full_prompt.split("\n")
    while lines and count_tokens("\n".join(lines)) > target_tokens:
        lines.pop(len(lines) // 2)
    return "\n".join(lines)

def check_budget(full_prompt, max_context, response_buffer=1000):
    """Check before sending; compress or trim content when over budget."""
    budget = max_context - response_buffer
    prompt_tokens = count_tokens(full_prompt)
    if prompt_tokens > budget:
        return compress_context(full_prompt, target_tokens=budget)
    return full_prompt
