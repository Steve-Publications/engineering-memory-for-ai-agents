# Chapter 11 | Handling Secrets and Sensitive Data | python | source.md line 2826
import re

SECRET_PATTERNS = [
    (r'(?i)(api[_-]?key|apikey)\s*[:=]\s*[A-Za-z0-9_-]{20,}', 'API_KEY'),
    (r'(?i)(password|passwd|pwd)\s*[:=]\s*\S+', 'PASSWORD'),
    (r'Bearer\s+[A-Za-z0-9._-]+', 'BEARER_TOKEN'),
    (r'AKIA[0-9A-Z]{16}', 'AWS_ACCESS_KEY'),
]

def detect_secrets(text):
    """Scan text for potential secrets."""
    findings = []
    for pattern, secret_type in SECRET_PATTERNS:
        matches = re.findall(pattern, text)
        if matches:
            findings.append({"type": secret_type, "matches": len(matches)})
    return findings

def sanitize_for_memory(text):
    """Redact secrets before storing in memory."""
    sanitized = text
    for pattern, _ in SECRET_PATTERNS:
        sanitized = re.sub(pattern, '[REDACTED]', sanitized)
    return sanitized
