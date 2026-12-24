
AURA_STRONG_TRIGGERS = (
    "aura", "auri", "aura regel", "fuzzy_map", "punctuation_map",
    "on_match_exec", "config/maps", "sl5_record.trigger",
    "settings_local", "vosk", "languagetool", "scratchpad",
    "catch-all", "regel erstellen", "regeln erstellen", "plugin",
)
AURA_SOFT_TRIGGERS = ("regel", "regeln", "config", "konfig", "map", "ordner")

def resolve_llm_profile_mode(full_match_text: str, user_input_raw: str) -> str:
    """Return 'TECH' for Aura-domain queries, else 'NORMAL'."""
    query = (user_input_raw or "").lower()
    if any(k in query for k in AURA_STRONG_TRIGGERS):
        return "TECH"
    is_aura_call = (full_match_text or "").lstrip().startswith(("aura", "auri"))
    if is_aura_call and any(k in query for k in AURA_SOFT_TRIGGERS):
        return "TECH"
    return "NORMAL"
