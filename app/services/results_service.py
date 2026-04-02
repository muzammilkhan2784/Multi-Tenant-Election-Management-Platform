from app.repositories import election_repository, vote_repository, society_repository


def get_results(db, election_id, session_user):
    role = session_user["role"]

    if role == "member":
        raise PermissionError("Members cannot view election results.")

    election = election_repository.get_election_by_id(db, election_id)
    if not election:
        raise LookupError("Election not found.")

    if election["status"] != "completed":
        raise ValueError("Results are only available for completed elections.")

    if role == "officer":
        if election["society_id"] != session_user["society_id"]:
            raise PermissionError("Not authorized to view this election.")

    elif role == "employee":
        assigned = society_repository.get_assigned_society_ids(db, session_user["user_id"])
        if election["society_id"] not in assigned:
            raise PermissionError("Not authorized to view this election.")

    offices = vote_repository.get_office_results(db, election_id)
    initiatives = vote_repository.get_initiative_results(db, election_id)

    return {
        "offices": [dict(r) for r in offices],
        "initiatives": [dict(r) for r in initiatives],
    }
