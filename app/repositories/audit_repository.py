def insert_audit_event(db, election_id, user_id, action, details=None):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO ballot_edit_audit (election_id, user_id, action, details, edited_at)
            VALUES (%s, %s, %s, %s, NOW())
            """,
            (election_id, user_id, action, details)
        )
