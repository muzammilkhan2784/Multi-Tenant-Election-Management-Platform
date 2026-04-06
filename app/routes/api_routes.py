"""
REST Layer — API Routes (Service Layer)

Responsibility: HTTP interface only.
  - Parses incoming JSON requests
  - Calls the appropriate business-layer service function
  - Maps Python exceptions to HTTP status codes
  - Returns JSON responses

Loose coupling: This layer does NOT contain any business logic,
validation rules, or SQL. It only translates between HTTP and the
business layer. Swapping Flask for another framework would only
require changes here, not in the services or repositories.

Layer communication (top → bottom, one-way only):
  REST layer (api_routes.py)
      ↓ calls
  Business layer (auth_service, election_service, voting_service, results_service)
      ↓ calls
  Data layer (repositories/*.py)
      ↓ queries
  PostgreSQL database
"""

from flask import Blueprint, request, session, jsonify
from app.db import get_db
from app.services import auth_service, election_service, voting_service, results_service

api_bp = Blueprint("api", __name__)


def _require_login():
    if "user_id" not in session:
        return jsonify({"message": "Not authenticated."}), 401
    return None


def _session_user():
    return {
        "user_id": session["user_id"],
        "society_id": session.get("society_id"),
        "role": session["role"],
        "first_name": session["first_name"],
        "last_name": session["last_name"],
    }


# ── Auth ──────────────────────────────────────────────────────────────────────

@api_bp.route("/auth/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"message": "Invalid request body."}), 400

    email = data.get("email", "").strip()
    password = data.get("password", "")

    try:
        db = get_db()
        user = auth_service.login(db, email, password)
    except ValueError as e:
        return jsonify({"message": str(e)}), 400
    except PermissionError as e:
        return jsonify({"message": str(e)}), 401

    session.clear()
    session["user_id"] = user["user_id"]
    session["society_id"] = user["society_id"]
    session["role"] = user["role"]
    session["first_name"] = user["first_name"]
    session["last_name"] = user["last_name"]

    return jsonify({"userId": user["user_id"], "role": user["role"]}), 200


@api_bp.route("/auth/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out."}), 200


# ── Current user ──────────────────────────────────────────────────────────────

@api_bp.route("/me")
def me():
    err = _require_login()
    if err:
        return err

    return jsonify({
        "user_id": session["user_id"],
        "society_id": session.get("society_id"),
        "role": session["role"],
        "first_name": session["first_name"],
        "last_name": session["last_name"],
    }), 200


# ── Elections ─────────────────────────────────────────────────────────────────

@api_bp.route("/elections")
def list_elections():
    err = _require_login()
    if err:
        return err

    db = get_db()
    elections = election_service.get_elections_for_user(db, _session_user())

    result = []
    for e in elections:
        result.append({
            "election_id": e["election_id"],
            "name": e["name"],
            "status": e["status"],
            "society_name": e["society_name"],
            "start_date": str(e["start_date"]) if e["start_date"] else None,
            "end_date": str(e["end_date"]) if e["end_date"] else None,
        })

    return jsonify(result), 200


@api_bp.route("/elections/<int:election_id>")
def get_election(election_id):
    err = _require_login()
    if err:
        return err

    db = get_db()
    try:
        data = election_service.get_election_with_ballot(db, election_id, _session_user())
    except LookupError as e:
        return jsonify({"message": str(e)}), 404
    except PermissionError as e:
        return jsonify({"message": str(e)}), 403

    # Serialize dates
    e = data["election"]
    e["start_date"] = str(e["start_date"]) if e.get("start_date") else None
    e["end_date"] = str(e["end_date"]) if e.get("end_date") else None

    return jsonify(data), 200


@api_bp.route("/elections/<int:election_id>/vote", methods=["POST"])
def submit_vote(election_id):
    err = _require_login()
    if err:
        return err

    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"message": "Invalid request body."}), 400

    db = get_db()
    try:
        voting_service.submit_vote(db, election_id, _session_user(), data)
    except LookupError as e:
        return jsonify({"message": str(e)}), 404
    except PermissionError as e:
        return jsonify({"message": str(e)}), 403
    except ValueError as e:
        return jsonify({"message": str(e)}), 409

    return jsonify({"message": "Vote submitted successfully."}), 200


@api_bp.route("/elections/<int:election_id>/results")
def get_results(election_id):
    err = _require_login()
    if err:
        return err

    db = get_db()
    try:
        data = results_service.get_results(db, election_id, _session_user())
    except LookupError as e:
        return jsonify({"message": str(e)}), 404
    except PermissionError as e:
        return jsonify({"message": str(e)}), 403
    except ValueError as e:
        return jsonify({"message": str(e)}), 409

    return jsonify(data), 200
