"""
Data Access Layer — InitiativeRepository

Raw SQL for initiatives and options. No business rules.
"""


def delete_initiatives_for_election(db, election_id):
    """Cascade deletes options and votes via FK ON DELETE CASCADE."""
    with db.cursor() as cur:
        cur.execute(
            "DELETE FROM initiative WHERE election_id = %s",
            (election_id,)
        )


def insert_initiative(db, election_id, title, description, display_order):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO initiative (election_id, title, description, display_order)
            VALUES (%s, %s, %s, %s)
            RETURNING initiative_id
            """,
            (election_id, title, description, display_order)
        )
        return cur.fetchone()["initiative_id"]


def insert_option(db, initiative_id, label, display_order):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO initiative_option (initiative_id, label, display_order)
            VALUES (%s, %s, %s)
            """,
            (initiative_id, label, display_order)
        )


def get_initiatives_for_election(db, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT initiative_id, title, description, display_order
            FROM initiative
            WHERE election_id = %s
            ORDER BY display_order
            """,
            (election_id,)
        )
        return cur.fetchall()


def get_options_for_initiative(db, initiative_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT option_id, label, display_order
            FROM initiative_option
            WHERE initiative_id = %s
            ORDER BY display_order
            """,
            (initiative_id,)
        )
        return cur.fetchall()
