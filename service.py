from datetime import date
import repository


class ValidationError(Exception):
    pass


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


ALLOWED_STATUSES = {"pending", "accepted", "rejected"}


def list_events() -> list[dict]:
    return repository.get_all_events()


def get_event(event_id: int) -> dict:
    event = repository.get_event_by_id(event_id)
    if not event:
        raise NotFoundError(f"Événement {event_id} introuvable.")
    return event


def list_students() -> list[dict]:
    return repository.get_all_students()


def list_registrations() -> list[dict]:
    return repository.get_all_registrations()


def get_registration(registration_id: int) -> dict:
    registration = repository.get_registration_by_id(registration_id)
    if not registration:
        raise NotFoundError(f"Inscription {registration_id} introuvable.")
    return registration


def create_registration(payload: dict | None) -> dict:
    if not isinstance(payload, dict):
        raise ValidationError("Corps JSON invalide ou manquant.")

    student_id = payload.get("student_id")
    event_id = payload.get("event_id")

    if student_id is None or event_id is None:
        raise ValidationError("Les champs 'student_id' et 'event_id' sont obligatoires.")

    if not isinstance(student_id, int) or not isinstance(event_id, int):
        raise ValidationError("'student_id' et 'event_id' doivent être des entiers.")

    student = repository.get_student_by_id(student_id)
    if not student:
        raise NotFoundError(f"Étudiant {student_id} introuvable.")

    event = repository.get_event_by_id(event_id)
    if not event:
        raise NotFoundError(f"Événement {event_id} introuvable.")

    if repository.find_active_registration(student_id, event_id):
        raise ConflictError("Cet étudiant est déjà inscrit à cet événement.")

    if event["available_seats"] <= 0:
        raise ConflictError("Aucune place disponible pour cet événement.")

    existing = repository.get_all_registrations()
    next_id = max((r["id"] for r in existing), default=0) + 1

    registration = {
        "id": next_id,
        "student_id": student_id,
        "event_id": event_id,
        "status": "pending",
        "registration_date": date.today().isoformat(),
    }

    event["available_seats"] -= 1
    return repository.save_registration(registration)


def update_registration_status(registration_id: int, payload: dict | None) -> dict:
    if not isinstance(payload, dict) or "status" not in payload:
        raise ValidationError("Le champ 'status' est obligatoire.")

    new_status = payload["status"]
    if new_status not in ALLOWED_STATUSES:
        raise ValidationError(
            f"Statut invalide. Valeurs autorisées : {', '.join(sorted(ALLOWED_STATUSES))}."
        )

    registration = get_registration(registration_id)
    event = get_event(registration["event_id"])
    old_status = registration["status"]

    if old_status != "rejected" and new_status == "rejected":
        event["available_seats"] += 1
    elif old_status == "rejected" and new_status != "rejected":
        if event["available_seats"] <= 0:
            raise ConflictError("Impossible de réactiver : l'événement est complet.")
        event["available_seats"] -= 1

    registration["status"] = new_status
    return registration