# RS2 Transaction Ledger Application

A full-stack secure transaction ledger built for the RS2 Candidate Evaluation.

## Architecture

```
├── backend/     Spring Boot 3 + JPA + Flyway + JWT + SpringDoc
├── frontend/    Vue 3 + TypeScript + Tailwind CSS 4 + Pinia + Vite
└── docker-compose.yml
```

**Database:** PostgreSQL (Supabase in production)

---

## Running Locally with Docker

```bash
docker compose up --build
```

- Frontend: http://localhost
- Backend API: http://localhost:8080
- Swagger UI: http://localhost:8080/swagger-ui.html
- OpenAPI JSON: http://localhost:8080/v3/api-docs

> When using Docker Compose, `VITE_API_URL` is left empty so the frontend uses relative paths served by nginx, which forwards `/api` calls to the backend via Docker networking.

---

## Running Without Docker

### Backend

Requirements: Java 21, Maven 3.9, PostgreSQL 14+

```bash
cd backend
# Set environment variables (or create application-local.yml)
export DATABASE_URL=jdbc:postgresql://localhost:5432/ledger
export DB_USERNAME=postgres
export DB_PASSWORD=postgres
export JWT_SECRET=your-secret-key-at-least-32-chars-long

mvn spring-boot:run
```

### Frontend

Requirements: Node.js 20+

```bash
cd frontend
npm install
# For local dev (proxies /api to localhost:8080 via Vite)
npm run dev
```

---

## Deploying to Railway + Supabase

### Step 1 — Set up Supabase

1. Create a project at [supabase.com](https://supabase.com)
2. In **Settings → Database**, copy the **Session Mode** connection string (port **5432**, not 6543)
3. Convert it to JDBC format:

   ```
   # Supabase gives:
   postgresql://postgres.[ref]:[password]@aws-0-[region].pooler.supabase.com:5432/postgres

   # Use as JDBC (prepend jdbc: and add SSL):
   jdbc:postgresql://aws-0-[region].pooler.supabase.com:5432/postgres?user=postgres.[ref]&password=[password]&sslmode=require
   ```

### Step 2 — Deploy Backend on Railway

1. Create a new Railway project → **New Service → GitHub Repo**
2. Set **Root Directory** to `backend/`
3. Railway will use the `Dockerfile` automatically
4. Set these environment variables in Railway:

| Variable               | Value                                                    |
| ---------------------- | -------------------------------------------------------- |
| `DATABASE_URL`         | Your Supabase JDBC URL from Step 1                       |
| `JWT_SECRET`           | A long random string (min 32 chars)                      |
| `CORS_ALLOWED_ORIGINS` | Your frontend Railway URL (add after deploying frontend) |

5. Railway auto-injects `PORT` — no action needed.
6. Note the generated backend URL (e.g. `https://ledger-backend.up.railway.app`)

### Step 3 — Deploy Frontend on Railway

1. Create another Railway service → same GitHub Repo
2. Set **Root Directory** to `frontend/`
3. Set build argument:

| Build Arg      | Value                                |
| -------------- | ------------------------------------ |
| `VITE_API_URL` | Your backend Railway URL from Step 2 |

4. Note the generated frontend URL and go back to the backend service to update `CORS_ALLOWED_ORIGINS`.

---

## API Endpoints

| Method | Path                 | Auth | Description                 |
| ------ | -------------------- | ---- | --------------------------- |
| `POST` | `/api/auth/register` | No   | Register a new user         |
| `POST` | `/api/auth/login`    | No   | Login → returns JWT         |
| `POST` | `/api/transactions`  | JWT  | Create a transaction        |
| `GET`  | `/api/transactions`  | JWT  | List paginated transactions |
| `GET`  | `/actuator/health`   | No   | Health check                |

### GET /api/transactions — Query Parameters

| Param       | Default     | Description                            |
| ----------- | ----------- | -------------------------------------- |
| `page`      | `0`         | Zero-based page number                 |
| `size`      | `10`        | Page size (max 100)                    |
| `sortBy`    | `createdAt` | `createdAt`, `amount`, or `currency`   |
| `sortDir`   | `desc`      | `asc` or `desc`                        |
| `startDate` | —           | ISO 8601 (e.g. `2024-01-01T00:00:00Z`) |
| `endDate`   | —           | ISO 8601                               |

---

## Security

- **JWT** — tokens expire after 24 hours (configurable via `JWT_EXPIRATION` env var in ms)
- **BOLA prevention** — all transaction queries are scoped to the authenticated user's ID
- **Password storage** — BCrypt with default strength (10 rounds)
- **CORS** — configured via `CORS_ALLOWED_ORIGINS` env var
- **Input validation** — amount > 0, IBAN format, currency 3-letter ISO, description ≤ 500 chars

---

## Database Schema

```sql
users        (id, username, email, password, created_at)
transactions (id, amount, currency, description, counterparty_iban, created_at, user_id → users.id)

Indexes:
  idx_transactions_user_id      — BOLA-safe user filtering
  idx_transactions_created_at   — date range queries
  idx_transactions_user_created — composite (user_id, created_at) for optimal paginated date-range queries
```

Migrations are managed by **Flyway** (`V1__init.sql`).

---

## Environment Variables Reference

### Backend

| Variable               | Required | Default                                   | Description                                   |
| ---------------------- | -------- | ----------------------------------------- | --------------------------------------------- |
| `DATABASE_URL`         | Yes      | `jdbc:postgresql://localhost:5432/ledger` | JDBC connection URL                           |
| `DB_USERNAME`          | No       | `postgres`                                | DB username (can be encoded in URL)           |
| `DB_PASSWORD`          | No       | `postgres`                                | DB password (can be encoded in URL)           |
| `JWT_SECRET`           | Yes      | _(dev default)_                           | Min 32-char secret for signing JWTs           |
| `JWT_EXPIRATION`       | No       | `86400000`                                | Token lifetime in ms                          |
| `CORS_ALLOWED_ORIGINS` | Yes      | `http://localhost:5173,...`               | Comma-separated allowed origins               |
| `PORT`                 | No       | `8080`                                    | Server port (Railway sets this automatically) |

### Frontend (build-time)

| Variable       | Description                                                                 |
| -------------- | --------------------------------------------------------------------------- |
| `VITE_API_URL` | Backend base URL (use full URL, e.g. `https://your-backend.up.railway.app`) |
