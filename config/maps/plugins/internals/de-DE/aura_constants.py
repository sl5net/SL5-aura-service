
# ZENTRALE AURA-VARIANTEN (DEUTSCH)
# Diese Liste kombiniert aura_reg und AURA_VARIANTS.
# Sie fängt Rauschen und Fehlinterpretationen des Vosk-Modells ab.

# aurasAhorn

_variants = (
    r'aachen|aber|a\wra|ava|ambra|anbraten brauche|Apparat|Ära|Auch|Aura|auras|auren|Aurora|Ahorn|aurore|auer|agora|'
    r'bohrer|brauche|buchen|burgess|cora|dora|doha|doran|doras|eure|eurer|hey|hoa|hoch|horror|'
    r'hurra|k|laura|lorenz|loser|Nora|Oase|obwohl|oh|ohh|ouh|ohr|ohren|Opera|obama|oral|Oprah|offenbar|Overlay|'
    r'Orange|ora|oradour|ore|ovh|oha|o\s+a\s+|ovale|over|prora|raucher|robe|roche|rohre|rohrer|rot|'
    r'ruhe|rum|samurai|suche|saurer|tore|thora|tore zu|uwe|woran|jura|zauberer|zoran|homer'
)

_auri_variants = r'Auri|auri|auris|aurie'
AURI_VARIANTS = fr'({_auri_variants})'
_aura_call_base = r'Aura|Aurora|laura|dora|Ära|hurra|prora'

def _get_variant_mode():
    try:
        from scripts.py.func.config.dynamic_settings import DynamicSettings
        return getattr(DynamicSettings(), "AURA_VARIANT_MODE", "aura_and_auri")
    except Exception:
        return "aura_and_auri"

if _get_variant_mode() == "auri_only":
    AURA_VARIANTS = AURI_VARIANTS
    AURA_CALL_VARIANTS = AURI_VARIANTS
else:
    AURA_VARIANTS = fr'({_variants}|{_auri_variants})'
    AURA_CALL_VARIANTS = fr'({_aura_call_base}|{_auri_variants})'
    
# Hurra zugedrücktOrangene suche Dokumenten
suche_reg = r'\b(suche|suchen|schufa|zu|buch)\b'

# Eure Dokumentation
# Wörter, die Vosk oft bei Stille/Rauschen halluziniert.
# Diese führen in der persistenten Session zu einem Reset des Puffers.
_wake_phantoms = (
    r'einen|münchen|zahlen|köln|nun unterstützen|essen|der disco|nun|haben|'
    r'morgen|sehen lassen können|ln|aachen|neben|bieten|oben|suchen|machen|'
    r'nein|frauen ab|alan|guten morgen|an|neben hugo|finden|kommen|boden|'
    r'ja|ab|obst|kuchen|es'
)

WAKE_PHANTOM = [
    "einen", "münchen", "zahlen", "köln", "essen",
    "der disco", "nun", "haben", "morgen", "ln",
    "aachen", "neben", "bieten", "oben", "suchen", "machen", "nein",
    "frauen ab", "alan", "guten morgen", "an", "neben hugo", "finden",
    "kommen", "boden", "ja", "ab", "obst", "kuchen", "es", "Essen", "dienen"
]

WAKE_PHANTOM_REGEX = fr'({_wake_phantoms})'
