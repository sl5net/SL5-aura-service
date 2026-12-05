# scripts/py/func/is_probable_password.py

"""
is_probable_password(s, *, min_length=6, min_entropy=3.0, require_classes=2, common_passwords=None)

Returns True if the string `s` looks like a password/secret.

Heuristics used (logical OR / combination of evidence):
 - Reject if s looks like an email or URL (very likely not a password)
 - Quick match against a small common-password set (if provided)
 - Check length and character-class diversity (lower/upper/digit/special)
 - Estimate Shannon entropy per char (and total entropy)
 - Detect long hex/base64 or repeated keyboard-like patterns

Parameters:
 - s: input string
 - min_length: minimum length to consider (shorter strings may still be passwords)
 - min_entropy: minimum bits-per-character entropy threshold (lower values -> more permissive)
 - require_classes: minimum number of distinct character classes required (0-4)
 - common_passwords: optional set/iterable of known common passwords
"""
import math
import re
from collections import Counter
from typing import Iterable, Optional

_email_re = re.compile(r'^[^@]+@[^@]+\.[^@]+$')
_url_re = re.compile(r'^[a-zA-Z][a-zA-Z0-9+.-]{1,10}://')
_hex_re = re.compile(r'^[0-9a-fA-F]{16,}$')
_base64_re = re.compile(r'^[A-Za-z0-9+/]+={0,2}$')

def _shannon_entropy(s: str) -> float:
    if not s:
        return 0.0
    counts = Counter(s)
    length = len(s)
    ent = -sum((cnt/length) * math.log2(cnt/length) for cnt in counts.values())
    return ent  # bits per character

def is_probable_password(
    s: str,
    *,
    min_length: int = 6,
    min_entropy: float = 3.0,
    require_classes: int = 2,
    common_passwords: Optional[Iterable[str]] = None,
) -> bool:
    if not isinstance(s, str) or not s:
        return False

    s_stripped = s.strip()
    # Reject obvious non-passwords
    if _email_re.match(s_stripped):
        return False
    if _url_re.match(s_stripped):
        return False

    # Optional common password check
    if common_passwords:
        if s_stripped in common_passwords:
            return True

    length = len(s_stripped)

    # Character classes
    classes = 0
    if re.search(r'[a-z]', s_stripped):
        classes += 1
    if re.search(r'[A-Z]', s_stripped):
        classes += 1
    if re.search(r'\d', s_stripped):
        classes += 1
    if re.search(r'[^A-Za-z0-9]', s_stripped):
        classes += 1

    # Fast heuristics that strongly indicate secrets
    # Long hex or base64 strings (likely keys)
    if length >= 32 and (_hex_re.match(s_stripped) or _base64_re.match(s_stripped)):
        return True

    # Entropy-based check
    ent_per_char = _shannon_entropy(s_stripped)
    total_entropy = ent_per_char * length

    # Decide:
    # - If it meets minimum classes and entropy, treat as password
    if classes >= require_classes and ent_per_char >= min_entropy:
        return True

    # - If it's short but contains mixed classes and special chars, consider it
    if length >= min_length and classes >= 2 and ent_per_char >= (min_entropy - 0.5):
        return True

    # - If it is moderately long (e.g., passphrase) even with lower per-char entropy
    if length >= 12 and total_entropy >= 30:
        return True

    return False
