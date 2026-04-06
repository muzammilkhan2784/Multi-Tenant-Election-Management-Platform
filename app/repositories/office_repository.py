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
