import re


def detect_suspects(text):

    text = text.lower()

    result = {

        "cantidad": None,
        "sexo": None,
        "edad": None,
        "movilidad": None
    }

    amount = re.search(
        r"(\d+)\s+(sujetos|masculinos|femeninas)",
        text
    )

    if amount:

        result["cantidad"] = int(
            amount.group(1)
        )

    age = re.search(
        r"(\d{2})\s+años",
        text
    )

    if age:

        result["edad"] = int(
            age.group(1)
        )

    if "masculino" in text:

        result["sexo"] = "masculino"

    elif "femenina" in text:

        result["sexo"] = "femenino"

    mobility_patterns = {

        "moto":"en moto",
        "pie":"a pie",
        "bicicleta":"en bicicleta",
        "auto":"en auto"
    }

    for mobility, pattern in mobility_patterns.items():

        if pattern in text:

            result["movilidad"] = mobility

            break

    return result