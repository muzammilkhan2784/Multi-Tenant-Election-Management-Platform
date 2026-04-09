"""
Data Access Layer — OfficeRepository

Raw SQL for offices. No business rules.
"""


def delete_offices_for_election(db, election_id):
    """Cascade deletes candidates too via FK ON DELETE CASCADE."""
    with db.cursor() as cur:
        cur.execute(
            "DELETE FROM office WHERE election_id = %s",
            (election_id,)
        )


def insert_office(db, election_id, title, votes_allowed, allow_write_in, display_order):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO office
                (election_id, title, votes_allowed, allow_write_in, display_order)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING office_id
            """,
            (election_id, title, votes_allowed, allow_write_in, display_order)
        )
        return cur.fetchone()["office_id"]


def get_offices_for_election(db, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT office_id, title, votes_allowed, allow_write_in, display_order
            FROM office
            WHERE election_id = %s
            ORDER BY display_order
            """,
            (election_id,)
        )
        return cur.fetchall()
