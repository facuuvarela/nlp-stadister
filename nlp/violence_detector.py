VIOLENCE_PATTERNS = {

    "arma_fuego": [
        "arma de fuego",
        "pistola",
        "revolver"
    ],

    "arma_blanca": [
        "cuchillo",
        "navaja",
        "punzante"
    ],

    "violencia_fisica": [
        "golpeo",
        "agredio",
        "lesiono"
    ],

    "amenaza_verbal": [
        "amenazo",
        "intimido"
    ]
}


def detect_violence(text):

    text = text.lower()

    for category, patterns in VIOLENCE_PATTERNS.items():

        for pattern in patterns:

            if pattern in text:

                return category, 0.95

    return "sin_violencia", 0.60