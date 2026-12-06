from flask import Blueprint, jsonify, request
import service
from service import ConflictError, NotFoundError, ValidationError

api_bp = Blueprint("api", __name__)


@api_bp.errorhandler(ValidationError)
def handle_validation_error(err: ValidationError):
    return jsonify({"error": str(err)}), 400


@api_bp.errorhandler(NotFoundError)
def handle_not_found_error(err: NotFoundError):
    return jsonify({"error": str(err)}), 404


@api_bp.errorhandler(ConflictError)
def handle_conflict_error(err: ConflictError):
    return jsonify({"error": str(err)}), 409


@api_bp.get("/events")
def get_events():
    return jsonify(service.list_events()), 200


@api_bp.get("/events/<int:event_id>")
def get_event(event_id: int):
    return jsonify(service.get_event(event_id)), 200


@api_bp.get("/students")
def get_students():
    return jsonify(service.list_students()), 200


@api_bp.post("/registrations")
def post_registration():
    payload = request.get_json(silent=True)
    created = service.create_registration(payload)
    return jsonify(created), 201


@api_bp.get("/registrations")
def get_registrations():
    return jsonify(service.list_registrations()), 200


@api_bp.get("/registrations/<int:registration_id>")
def get_registration(registration_id: int):
    return jsonify(service.get_registration(registration_id)), 200


@api_bp.patch("/registrations/<int:registration_id>")
def patch_registration(registration_id: int):
    payload = request.get_json(silent=True)
    updated = service.update_registration_status(registration_id, payload)
    return jsonify(updated), 200