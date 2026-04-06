"""
Data Access Layer — UserRepository

Responsibility: Raw database reads and writes for the 'user' table.

Loose coupling: This module has NO knowledge of HTTP, Flask sessions,
or business rules. It only receives a db connection and plain values,
and returns raw data rows. The business layer (auth_service, etc.)
decides what to DO with those rows.
"""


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
