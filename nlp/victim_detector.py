import re


VICTIM_PATTERNS = {

    "peaton": [
        "peaton",
        "caminaba",
        "circulaba a pie"
    ],

    "motociclista": [
        "moto",
        "motocicleta"
    ],

    "ciclista": [
        "bicicleta",
        "ciclista"
    ],

    "automovilista": [
        "auto",
        "automovil",
        "vehiculo"
    ],

    "comercio": [
        "local",
        "negocio",
        "kiosco",
        "comercio"
    ],

    "vivienda": [
        "domicilio",
        "casa",
        "vivienda"
    ],

    "repartidor": [
        "delivery",
        "repartidor"
    ],

    "taxista": [
        "taxi",
        "taxista"
    ],

    "remis": [
        "remis"
    ]
}


def detect_victim(text):

    text = text.lower()

    for category, patterns in VICTIM_PATTERNS.items():

        for pattern in patterns:

            if pattern in text:

                return category, 0.90

    return "desconocido", 0.20