# American Dream Election System

A web-based election platform for professional societies (IEEE, ACM, etc.) built with Flask and PostgreSQL.

## Live Demo

[https://thefoofighters.webdev.gccis.rit.edu/](https://thefoofighters.webdev.gccis.rit.edu/)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3 / Flask |
| Database | PostgreSQL (psycopg3) |
| Frontend | Vanilla JS + Tailwind CSS |
| Auth | Flask sessions + bcrypt |

---

## Architecture

Strict 3-layer separation:

```
HTTP Request
    ↓
app/routes/api_routes.py      ← REST layer: HTTP in/out, owns transactions (with db:)
    ↓
app/services/                 ← Business layer: role checks, validation, state rules
    ↓
app/repositories/             ← Data layer: raw parameterized SQL only
    ↓
PostgreSQL
```

**Transaction boundaries** are owned exclusively by the route layer using psycopg3's `with db:` context manager, which auto-commits on success and rolls back on any exception.

**N+1 queries** are eliminated via JOIN queries in the repository layer. Candidates are fetched with their offices in a single query; options are fetched with their initiatives in a single query. Grouping happens in Python.

---

## Project Structure

```
election-system/
├── app/
│   ├── __init__.py              # App factory, blueprint registration, static file serving
│   ├── config.py                # Config from .env
│   ├── db.py                    # psycopg3 connection with dict_row
│   ├── routes/
│   │   ├── auth_routes.py       # POST /auth/login, POST /auth/logout
│   │   └── api_routes.py        # All REST endpoints
│   ├── services/
│   │   ├── ballot_service.py    # Election creation, ballot save/publish
│   │   ├── voting_service.py    # Vote submission (role + society + duplicate checks)
│   │   ├── election_service.py  # Role-based election listing + ballot fetch
│   │   └── user_service.py      # Admin user management
│   └── repositories/
│       ├── election_repository.py
│       ├── office_repository.py
│       ├── initiative_repository.py
│       ├── candidate_repository.py
│       ├── vote_repository.py
│       ├── society_repository.py
│       ├── user_repository.py
│       └── audit_repository.py
├── frontend/
│   ├── login.html
│   ├── dashboard.html / dashboard.js
│   ├── ballot.html / ballot.js
│   ├── ballot-editor.html / ballot-editor.js
│   ├── results.html / results.js
│   └── applogo.png
├── database/
│   ├── DDL_FooFighters.sql      # Schema
│   └── seed.py                  # Test data loader
├── tests/
│   └── test_*.py                # Unit tests (29 tests)
├── run.py                       # Dev server entry point
├── requirements.txt
└── .env                         # Not committed — see setup below
```

---

## Roles

| Role | Can do |
|---|---|
| `member` | Vote on active elections in their society |
| `officer` | Vote + view results |
| `employee` | Create elections, build ballots, publish |
| `admin` | Everything + user management |

---

## Election States

```
draft → active → completed
```

- **draft**: ballot can be edited by employees/admins
- **active**: members/officers can vote; ballot is locked
- **completed**: voting closed; results visible

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/auth/login` | Login |
| POST | `/auth/logout` | Logout |
| GET | `/api/me` | Current user info |
| GET | `/api/elections` | List elections (role-filtered) |
| POST | `/api/elections` | Create election (employee/admin) |
| GET | `/api/elections/<id>` | Get election + full ballot |
| PUT | `/api/elections/<id>/ballot` | Save ballot (draft only) |
| POST | `/api/elections/<id>/publish` | Publish election |
| POST | `/api/elections/<id>/vote` | Submit vote |
| GET | `/api/elections/<id>/results` | View results |
| GET | `/api/societies` | List societies |
| GET | `/api/users` | List users (admin) |
| POST | `/api/users` | Create user (admin) |
| PUT | `/api/users/<id>` | Update user (admin) |

---

## Setup

### 1. Clone and install

```bash
git clone <repo-url>
cd election-project-foofighters
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment

Create a `.env` file (never commit this):

```
DATABASE_URL=postgresql://user:password@host/dbname
SECRET_KEY=your-secret-key
FLASK_ENV=development
```

### 3. Set up the database

```bash
psql -U postgres -f database/DDL_FooFighters.sql
python3 database/seed.py
```

### 4. Run

```bash
python3 run.py
```

---

## Test Users (after running seed.py)

| Email | Password | Role |
|---|---|---|
| `admin@elections.org` | `password123` | admin |
| `jsmith@ieee.org` | `password123` | employee |
| `bob@ieee.org` | `password123` | officer (IEEE) |
| `alice@ieee.org` | `password123` | member (IEEE) |
| `carol@acm.org` | `password123` | member (ACM) |

---

## Running Tests

```bash
python3 -m pytest tests/ -v
```

29 unit tests covering services and repositories.
