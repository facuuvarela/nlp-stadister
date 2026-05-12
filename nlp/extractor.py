from nlp.victim_detector import detect_victim
from nlp.object_detector import detect_objects
from nlp.violence_detector import detect_violence
from nlp.suspect_detector import detect_suspects


def process_summary(text):

    victim, victim_score = detect_victim(text)

    objects, object_score = detect_objects(text)

    violence, violence_score = detect_violence(text)

    suspects = detect_suspects(text)

    return {

        "victima_detectada": victim,
        "victima_score": victim_score,

        "objetos_detectados": objects,
        "objetos_score": object_score,

        "violencia_detectada": violence,
        "violencia_score": violence_score,

        "sospechosos_detectados": suspects
    }