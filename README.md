# TaskFlow – Task Manager

A full-stack Task Manager web application built with **FastAPI** (backend) and **vanilla HTML/CSS/JS** (frontend).

🔗 **Live Demo**: [https://YOUR-FRONTEND-URL.onrender.com](https://YOUR-FRONTEND-URL.onrender.com)  
📖 **API Docs**: [https://YOUR-BACKEND-URL.onrender.com/docs](https://YOUR-BACKEND-URL.onrender.com/docs)

---

## Features

- ✅ User registration & login with JWT authentication
- ✅ Password hashing with bcrypt
- ✅ Create, view, update, delete tasks (CRUD)
- ✅ Mark tasks as completed
- ✅ Filter tasks by status (`?completed=true/false`)
- ✅ Pagination support
- ✅ Users can only access their own tasks
- ✅ Clean folder structure
- ✅ Pytest test suite
- ✅ Dockerfile included
- ✅ Deployed on Render

---

## Tech Stack

| Layer     | Technology                        |
|-----------|-----------------------------------|
| Backend   | FastAPI, Python 3.11              |
| Database  | SQLite (dev) / PostgreSQL (prod)  |
| ORM       | SQLAlchemy                        |
| Auth      | JWT (python-jose) + bcrypt        |
| Frontend  | HTML, CSS, Vanilla JavaScript     |
| Testing   | Pytest, HTTPX                     |
| Deploy    | Render                            |

---

## Project Structure

```
taskmanager/
├── backend/
│   ├── main.py                  # FastAPI app entry point
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env.example
│   ├── db/
│   │   └── database.py          # DB engine & session
│   ├── models/
│   │   ├── user.py              # User SQLAlchemy model
│   │   └── task.py              # Task SQLAlchemy model
│   ├── schemas/
│   │   ├── auth.py              # Pydantic auth schemas
│   │   └── task.py              # Pydantic task schemas
│   ├── core/
│   │   └── security.py          # JWT, hashing, auth dependency
│   ├── routers/
│   │   ├── auth.py              # /register, /login
│   │   └── tasks.py             # /tasks CRUD endpoints
│   └── tests/
│       └── test_main.py         # Pytest test cases
└── frontend/
    └── index.html               # Single-page frontend app
```

---

## API Endpoints

### Authentication
| Method | Endpoint    | Description       |
|--------|-------------|-------------------|
| POST   | `/register` | Register new user |
| POST   | `/login`    | Login, get JWT    |

### Tasks (require `Authorization: Bearer <token>`)
| Method | Endpoint         | Description             |
|--------|------------------|-------------------------|
| POST   | `/tasks`         | Create a task           |
| GET    | `/tasks`         | Get all tasks (paginated)|
| GET    | `/tasks/{id}`    | Get a specific task     |
| PUT    | `/tasks/{id}`    | Update a task           |
| DELETE | `/tasks/{id}`    | Delete a task           |

**Query params for GET /tasks:**
- `?page=1&per_page=10` — pagination
- `?completed=true` or `?completed=false` — filter

---

## Local Setup

### Prerequisites
- Python 3.10+
- pip

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/taskflow.git
cd taskflow
```

### 2. Set up the backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables
```bash
cp .env.example .env
# Edit .env and set a strong SECRET_KEY
```

### 4. Run the backend
```bash
uvicorn main:app --reload
# API running at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### 5. Run the frontend
Open `frontend/index.html` directly in your browser, or serve it:
```bash
cd ../frontend
python -m http.server 5500
# Frontend at http://localhost:5500
```

> The frontend auto-detects localhost and points to `http://localhost:8000`.

---

## Environment Variables

| Variable                    | Description                        | Default         |
|-----------------------------|------------------------------------|-----------------|
| `SECRET_KEY`                | JWT signing secret (change this!)  | *(required)*    |
| `ALGORITHM`                 | JWT algorithm                      | `HS256`         |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiry in minutes          | `30`            |
| `DATABASE_URL`              | Database connection string         | `sqlite:///./taskmanager.db` |

---

## Running Tests

```bash
cd backend
pytest tests/ -v
```

---

## Deployment (Render)

### Backend
1. Go to [render.com](https://render.com) → **New Web Service**
2. Connect your GitHub repo
3. Set **Root Directory** to `backend`
4. **Build Command**: `pip install -r requirements.txt`
5. **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables:
   - `SECRET_KEY` = (generate a strong random key)
   - `ALGORITHM` = `HS256`
   - `ACCESS_TOKEN_EXPIRE_MINUTES` = `30`
   - `DATABASE_URL` = `sqlite:///./taskmanager.db`
7. Deploy!

### Frontend
1. Go to [render.com](https://render.com) → **New Static Site**
2. Connect your GitHub repo
3. Set **Root Directory** to `frontend`
4. **Publish Directory**: `.`
5. Before deploying, update the `API` URL in `frontend/index.html`:
   ```js
   const API = 'https://YOUR-BACKEND-URL.onrender.com';
   ```
6. Deploy!

---

## Docker (Optional)

```bash
cd backend
docker build -t taskflow-api .
docker run -p 8000:8000 --env-file .env taskflow-api
```

---

## Author

Built for the **Weboin Technologies Python Developer Intern Assessment**.
