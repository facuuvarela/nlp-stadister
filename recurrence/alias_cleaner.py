import re

STOPWORDS = {
    "el",
    "la",
    "alias"
}


def normalize_alias(alias):

    if not alias:
        return ""

    alias = alias.lower()

    alias = re.sub(
        r"[^a-záéíóúñ ]",
        "",
        alias
    )

    words = [
        w for w in alias.split()
        if w not in STOPWORDS
    ]

    return " ".join(words)