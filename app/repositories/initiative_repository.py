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
