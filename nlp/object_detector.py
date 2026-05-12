OBJECTS = {

    "celular",
    "moto",
    "bicicleta",
    "billetera",
    "dinero",
    "mochila",
    "documentacion",
    "auto",
    "cartera",
    "herramientas",
    "casco",
    "tablet"
}


def detect_objects(text):

    text = text.lower()

    found = []

    for obj in OBJECTS:

        if obj in text:

            found.append(obj)

    confidence = 0.9 if found else 0.2

    return found, confidence