"""
Data Access Layer — ElectionRepository

Responsibility: Raw database reads and writes for elections.

Loose coupling: No business rules here. Filtering by role, checking
access rights, and deciding which elections a user may see is entirely
the responsibility of the business layer (election_service.py).
This module only runs the SQL it is told to run.
"""


def list_elections(db, society_id=None, society_ids=None):
    with db.cursor() as cur:
        if society_id is not None:
            cur.execute(
                """
                SELECT e.election_id, e.name, e.status,
                       e.start_date, e.end_date, s.name AS society_name
                FROM election e
                JOIN society s ON s.society_id = e.society_id
                WHERE e.society_id = %s
                ORDER BY e.start_date DESC
                """,
                (society_id,)
            )
        elif society_ids is not None:
            cur.execute(
                """
                SELECT e.election_id, e.name, e.status,
                       e.start_date, e.end_date, s.name AS society_name
                FROM election e
                JOIN society s ON s.society_id = e.society_id
                WHERE e.society_id = ANY(%s)
                ORDER BY e.start_date DESC
                """,
                (society_ids,)
            )
        else:
            cur.execute(
                """
                SELECT e.election_id, e.name, e.status,
                       e.start_date, e.end_date, s.name AS society_name
                FROM election e
                JOIN society s ON s.society_id = e.society_id
                ORDER BY e.start_date DESC
                """
            )
        return cur.fetchall()


def get_election_by_id(db, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT e.election_id, e.society_id, e.name, e.status,
                   e.start_date, e.end_date, e.description, e.instructions,
                   s.name AS society_name
            FROM election e
            JOIN society s ON s.society_id = e.society_id
            WHERE e.election_id = %s
            """,
            (election_id,)
        )
        return cur.fetchone()
