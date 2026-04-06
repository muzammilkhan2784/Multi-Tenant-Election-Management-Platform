def get_assigned_society_ids(db, user_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT society_id
            FROM employee_society_assignment
            WHERE user_id = %s
            """,
            (user_id,)
        )
        rows = cur.fetchall()
        return [r["society_id"] for r in rows]
