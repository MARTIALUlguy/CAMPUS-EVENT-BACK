students = [
    {
        "id": 1,
        "first_name": "Alice",
        "last_name": "Dupont",
        "email": "alice.dupont@univ.fr",
        "student_number": "E2026001",
    },
    {
        "id": 2,
        "first_name": "Lucas",
        "last_name": "Martin",
        "email": "lucas.martin@univ.fr",
        "student_number": "E2026002",
    },
    {
        "id": 3,
        "first_name": "Ines",
        "last_name": "Bernard",
        "email": "ines.bernard@univ.fr",
        "student_number": "E2026003",
    },
]

events = [
    {
        "id": 1,
        "title": "Forum Entreprises IT",
        "description": "Rencontre avec les recruteurs et offres d'alternance.",
        "date": "2026-12-15T14:00:00",
        "location": "Amphithéâtre A",
        "capacity": 50,
        "available_seats": 50,
    },
    {
        "id": 2,
        "title": "Atelier Architecture REST et Python",
        "description": "Mise en pratique d'APIs web avec Flask.",
        "date": "2026-12-18T10:00:00",
        "location": "Salle B204",
        "capacity": 1,
        "available_seats": 1,
    },
]

registrations = []


def get_all_students() -> list[dict]:
    return students


def get_student_by_id(student_id: int) -> dict | None:
    return next((s for s in students if s["id"] == student_id), None)


def get_all_events() -> list[dict]:
    return events


def get_event_by_id(event_id: int) -> dict | None:
    return next((e for e in events if e["id"] == event_id), None)


def get_all_registrations() -> list[dict]:
    return registrations


def get_registration_by_id(registration_id: int) -> dict | None:
    return next((r for r in registrations if r["id"] == registration_id), None)


def find_active_registration(student_id: int, event_id: int) -> dict | None:
    return next(
        (
            r
            for r in registrations
            if r["student_id"] == student_id
            and r["event_id"] == event_id
            and r["status"] != "rejected"
        ),
        None,
    )


def save_registration(registration: dict) -> dict:
    registrations.append(registration)
    return registration