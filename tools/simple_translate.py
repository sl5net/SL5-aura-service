# tools/simple_translate.py


import argparse
import subprocess
import sys

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from looks_like_secret import looks_like_secret

TRANSLATION_COMMAND = "trans"


def translate_with_argos_text(
    text: str,
    source_lang: str,
    target_lang: str,
) -> tuple[str | None, str | None]:

    """Translates text offline using local Argos Translate."""
    try:
        from i18n.argos_engine import translate_with_argos
    except ImportError as exc:
        return None, f"Argos engine unavailable: {exc}"
    lines = translate_with_argos(text, source_lang, target_lang)
    lines = translate_with_argos(text, source_lang, target_lang)
    if lines is None:
        return None, f"Argos translation failed ({source_lang}->{target_lang})."
    return "\n".join(lines).strip(), None


def translate_text(
    text: str,
    target_lang: str,
    engine: str = "trans",
    source_lang: str = "de",
) -> tuple[str | None, str | None]:
    """
    Übersetzt Text mit 'translate-shell' (trans).
    Gibt ein Tupel zurück: (ergebnis, fehler).
    Im Erfolgsfall ist fehler=None, im Fehlerfall ist ergebnis=None.
    """
    if not text.strip():
        return "", None # Leerer Input, kein Fehler


    if looks_like_secret(text):
        return text, None

    if engine == "argos":
        return translate_with_argos_text(text, source_lang, target_lang)
        return text

    # '-b' für "brief mode" (nur die Übersetzung)
    # '--no-ansi' entfernt Farbcodes
    cmd_args = [TRANSLATION_COMMAND, "-b", "--no-ansi", "-t", target_lang, text]

    try:
        result = subprocess.run(
            cmd_args,
            check=True,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        # Erfolgreiche Übersetzung zurückgeben
        return result.stdout.strip(), None

    except subprocess.CalledProcessError as e:
        # Fehler von 'trans' selbst (z.B. ungültige Sprache)
        error_message = f"Fehler von 'trans': {e.stderr.strip()}"
        return None, error_message
    except FileNotFoundError:
        # 'trans' ist nicht installiert oder nicht im PATH
        error_message = f"Fehler: '{TRANSLATION_COMMAND}' nicht gefunden. Ist translate-shell installiert?"
        return None, error_message

def main():
    """
    Hauptfunktion: Nimmt Argumente von der Kommandozeile,
    führt die Übersetzung durch und gibt das Ergebnis aus.
    """
    # Erwartet 3 Argumente: skript.py "text zum übersetzen" ziel-sprache

    parser = argparse.ArgumentParser(description="Translate text via trans or argos.")
    parser.add_argument("text", help="Text to translate")
    parser.add_argument("target_language", help="Target language code")
    parser.add_argument("--engine", choices=("trans", "argos"), default="trans")
    parser.add_argument("--source-lang", default="de")
    args = parser.parse_args()

    translated_text, error = translate_text(
        args.text,
        args.target_language,
        engine=args.engine,
        source_lang=args.source_lang,
    )

    if error:
        # Fehlerfall: Fehlermeldung auf stderr und mit Fehlercode beenden
        print(error, file=sys.stderr)
        sys.exit(1)
    else:
        # Erfolgsfall: Ergebnis auf stdout ausgeben
        print(translated_text)
        return translated_text
        sys.exit(0)

if __name__ == "__main__":
    main()
























