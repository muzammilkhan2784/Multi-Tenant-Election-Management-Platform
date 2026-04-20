def insert_audit_event(db, election_id, user_id, action, details=None):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO ballot_edit_audit (election_id, user_id, action, details, edited_at)
            VALUES (%s, %s, %s, %s, NOW())
            """,
            (election_id, user_id, action, details)
        )


def list_ballot_audit_events(db):
    """All ballot edit / publish events, newest first."""
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT bea.audit_id, bea.action, bea.details,
                   bea.edited_at,
                   e.name  AS election_name,
                   u.first_name || ' ' || u.last_name AS user_name,
                   u.email AS user_email
            FROM ballot_edit_audit bea
            JOIN election e ON e.election_id = bea.election_id
            JOIN "user"   u ON u.user_id     = bea.user_id
            ORDER BY bea.edited_at DESC
            LIMIT 200
            """
        )
        return cur.fetchall()


def list_vote_activity(db):
    """Who voted in which election, newest first."""
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT v.submitted_at,
                   e.name  AS election_name,
                   u.first_name || ' ' || u.last_name AS user_name,
                   u.email AS user_email
            FROM vote v
            JOIN election e ON e.election_id = v.election_id
            JOIN "user"   u ON u.user_id     = v.user_id
            ORDER BY v.submitted_at DESC
            LIMIT 200
            """
        )
        return cur.fetchall()
