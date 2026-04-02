def get_user_by_email(db, email):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT user_id, society_id, email, password_hash,
                   first_name, last_name, role, status
            FROM "user"
            WHERE email = %s
            """,
            (email,)
        )
        return cur.fetchone()


def get_user_by_id(db, user_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT user_id, society_id, email,
                   first_name, last_name, role, status
            FROM "user"
            WHERE user_id = %s
            """,
            (user_id,)
        )
        return cur.fetchone()
