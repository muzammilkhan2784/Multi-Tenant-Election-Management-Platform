def has_user_voted(db, user_id, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT 1 FROM vote
            WHERE user_id = %s AND election_id = %s
            """,
            (user_id, election_id)
        )
        return cur.fetchone() is not None


def insert_vote(db, user_id, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO vote (user_id, election_id, submitted_at)
            VALUES (%s, %s, NOW())
            RETURNING vote_id
            """,
            (user_id, election_id)
        )
        return cur.fetchone()


def insert_candidate_vote(db, vote_id, office_id, candidate_id):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO candidate_vote (vote_id, office_id, candidate_id)
            VALUES (%s, %s, %s)
            """,
            (vote_id, office_id, candidate_id)
        )


def insert_write_in_vote(db, vote_id, office_id, write_in_name):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO candidate_vote (vote_id, office_id, write_in_name)
            VALUES (%s, %s, %s)
            """,
            (vote_id, office_id, write_in_name)
        )


def insert_initiative_vote(db, vote_id, initiative_id, option_id):
    with db.cursor() as cur:
        cur.execute(
            """
            INSERT INTO initiative_vote (vote_id, initiative_id, option_id)
            VALUES (%s, %s, %s)
            """,
            (vote_id, initiative_id, option_id)
        )


def get_office_results(db, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT o.office_id, o.title,
                   c.name,
                   COUNT(cv.candidate_vote_id) AS votes
            FROM office o
            JOIN candidate c ON c.office_id = o.office_id
            LEFT JOIN candidate_vote cv ON cv.candidate_id = c.candidate_id
            WHERE o.election_id = %s
            GROUP BY o.office_id, o.title, o.display_order, c.candidate_id, c.name, c.display_order
            ORDER BY o.display_order, c.display_order
            """,
            (election_id,)
        )
        return cur.fetchall()


def get_initiative_results(db, election_id):
    with db.cursor() as cur:
        cur.execute(
            """
            SELECT i.initiative_id, i.title,
                   io.option_id, io.label,
                   COUNT(iv.initiative_vote_id) AS votes
            FROM initiative i
            JOIN initiative_option io ON io.initiative_id = i.initiative_id
            LEFT JOIN initiative_vote iv ON iv.option_id = io.option_id
            WHERE i.election_id = %s
            GROUP BY i.initiative_id, i.title, i.display_order,
                     io.option_id, io.label, io.display_order
            ORDER BY i.display_order, io.display_order
            """,
            (election_id,)
        )
        return cur.fetchall()
