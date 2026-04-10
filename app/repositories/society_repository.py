"""
Data Access Layer — SocietyRepository

Raw SQL for societies and employee assignments. No business rules.
"""


def list_societies(db, society_ids=None):
    with db.cursor() as cur:
        if society_ids:
            cur.execute(
                """
                SELECT society_id, name, description
                FROM society
                WHERE society_id = ANY(%s)
                ORDER BY name
                """,
                (society_ids,)
            )
        else:
            cur.execute(
                """
                SELECT society_id, name, description
                FROM society
                ORDER BY name
                """
            )
        return cur.fetchall()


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
        return [r["society_id"] for r in cur.fetchall()]
