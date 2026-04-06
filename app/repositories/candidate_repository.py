def get_candidates_for_office(db, office_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT candidate_id, name, title_position, biography, photo_url, display_order
            FROM candidate
            WHERE office_id = %s
            ORDER BY display_order
            """,
            (office_id,)
        )
        return cur.fetchall()
