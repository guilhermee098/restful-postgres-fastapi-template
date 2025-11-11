# PostgreSQL CRUD API with FastAPI

> 🎓 **Educational Project**: A production-ready RESTful API demonstrating best practices for building scalable backend applications with FastAPI, PostgreSQL, and SQLAlchemy.

[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-13+-blue.svg)](https://www.postgresql.org/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0+-red.svg)](https://www.sqlalchemy.org/)

---

## 📋 Table of Contents

- [About](#about)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Database Migrations](#database-migrations)
- [Best Practices Implemented](#best-practices-implemented)
- [Learning Resources](#learning-resources)
- [Common Issues](#common-issues)

---

## 🎯 About

This project is a **study repository** showcasing how to build a modern, production-ready RESTful API using FastAPI and PostgreSQL. It implements a complete user management system with full CRUD operations, following industry-standard software architecture patterns.

### What You'll Learn

- ✅ Clean architecture with separation of concerns
- ✅ Repository pattern for data access
- ✅ Service layer for business logic
- ✅ Database migrations with Alembic
- ✅ Connection pooling and transaction management
- ✅ RESTful API design principles
- ✅ Dependency injection in FastAPI
- ✅ Pydantic schemas for validation
- ✅ Type safety with Python type hints

---

## ✨ Features

### Core Functionality

- 📝 **Create** users with email validation
- 📖 **Read** users (individual or paginated list)
- ✏️ **Update** users (full or partial updates)
- 🗑️ **Delete** users
- 🔍 **Email uniqueness** validation
- ⏰ **Automatic timestamps** (created_at, updated_at)

### Technical Features

- 🚀 Async-ready FastAPI framework
- 🗄️ PostgreSQL with SQLAlchemy ORM
- 🔄 Database migrations with Alembic
- 🏊 Connection pooling for performance
- 📊 Interactive API documentation (Swagger UI)
- ✅ Request/response validation with Pydantic
- 🎨 CORS middleware for frontend integration
- 🔒 Type-safe codebase with Python type hints

---

## 🏗️ Architecture

This project follows a **layered architecture** pattern:

```
┌─────────────────────────────────────────────────────┐
│                   Client (Browser/App)               │
└──────────────────────┬──────────────────────────────┘
                       │ HTTP/JSON
                       ↓
┌─────────────────────────────────────────────────────┐
│  API Layer (Routes)                                 │
│  • user_routes.py                                   │
│  • HTTP methods, status codes, error handling       │
└──────────────────────┬──────────────────────────────┘
                       │ Pydantic Schemas
                       ↓
┌─────────────────────────────────────────────────────┐
│  Service Layer (Business Logic)                     │
│  • user_service.py                                  │
│  • Validation, orchestration, data transformation   │
└──────────────────────┬──────────────────────────────┘
                       │ Domain Models
                       ↓
┌─────────────────────────────────────────────────────┐
│  Repository Layer (Data Access)                     │
│  • base_repository.py (generic CRUD)                │
│  • user_repository.py (user-specific queries)       │
└──────────────────────┬──────────────────────────────┘
                       │ SQLAlchemy ORM
                       ↓
┌─────────────────────────────────────────────────────┐
│  Database (PostgreSQL)                              │
└─────────────────────────────────────────────────────┘
```

### Layer Responsibilities

| Layer          | Responsibility                       | Example                             |
| -------------- | ------------------------------------ | ----------------------------------- |
| **API**        | HTTP handling, routing, status codes | `POST /users/` returns 201          |
| **Service**    | Business logic, validation           | Check if email already exists       |
| **Repository** | Database operations                  | Execute SQL queries via ORM         |
| **Model**      | Data structure                       | SQLAlchemy models, Pydantic schemas |

---

## 🛠️ Tech Stack

| Technology     | Purpose                         | Version |
| -------------- | ------------------------------- | ------- |
| **FastAPI**    | Web framework                   | Latest  |
| **PostgreSQL** | Database                        | 13+     |
| **SQLAlchemy** | ORM (Object-Relational Mapping) | 2.0+    |
| **Alembic**    | Database migrations             | Latest  |
| **Pydantic**   | Data validation                 | 2.0+    |
| **psycopg2**   | PostgreSQL adapter              | Latest  |
| **Uvicorn**    | ASGI server                     | Latest  |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- PostgreSQL 13 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd postgres-app
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv

   # Windows
   .\venv\Scripts\activate

   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables**

   Create a `.env` file in the project root:

   ```env
   POSTGRES_CONNECTION_STRING=postgresql://username:password@localhost:5432/your_database
   ```

5. **Run database migrations**

   ```bash
   alembic upgrade head
   ```

6. **Start the development server**

   ```bash
   uvicorn src.main:app --reload
   ```

7. **Access the API**
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

---

## 📁 Project Structure

```
postgres-app/
├── alembic/                      # Database migrations
│   ├── versions/                 # Migration files
│   │   └── xxx_create_users_table.py
│   ├── env.py                    # Alembic configuration
│   └── script.py.mako           # Migration template
│
├── src/                          # Source code
│   ├── models/                   # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   ├── base.py              # Base declarative model
│   │   └── user.py              # User database model
│   │
│   ├── schemas/                  # Pydantic schemas
│   │   ├── __init__.py
│   │   └── user.py              # User validation schemas
│   │
│   ├── repositories/             # Data access layer
│   │   ├── __init__.py
│   │   ├── database.py          # DB session management
│   │   ├── base_repository.py   # Generic CRUD operations
│   │   └── user_repository.py   # User-specific queries
│   │
│   ├── services/                 # Business logic layer
│   │   ├── __init__.py
│   │   └── user_service.py      # User business logic
│   │
│   ├── routes/                   # API endpoints
│   │   ├── __init__.py
│   │   └── user_routes.py       # User REST endpoints
│   │
│   ├── config.py                 # Configuration settings
│   └── main.py                   # FastAPI application
│
├── .env                          # Environment variables (not in git)
├── .gitignore                    # Git ignore rules
├── alembic.ini                   # Alembic configuration
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

---

## 📚 API Documentation

### Endpoints

#### Health Check

```http
GET /
```

Returns API health status.

**Response (200 OK):**

```json
{
  "status": "healthy",
  "message": "PostgreSQL API is running!",
  "version": "1.0.0"
}
```

---

#### Create User

```http
POST /users/
```

**Request Body:**

```json
{
  "name": "John Doe",
  "email": "john@example.com"
}
```

**Response (201 Created):**

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "created_at": "2025-11-11T12:34:56.789Z",
  "updated_at": "2025-11-11T12:34:56.789Z"
}
```

**Errors:**

- `409 Conflict` - Email already exists
- `422 Unprocessable Entity` - Invalid input

---

#### List Users

```http
GET /users/?skip=0&limit=10
```

**Query Parameters:**

- `skip` (optional): Number of records to skip (default: 0)
- `limit` (optional): Maximum records to return (default: 10, max: 100)

**Response (200 OK):**

```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "created_at": "2025-11-11T12:34:56.789Z",
    "updated_at": "2025-11-11T12:34:56.789Z"
  }
]
```

---

#### Get User by ID

```http
GET /users/{user_id}
```

**Response (200 OK):**

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "created_at": "2025-11-11T12:34:56.789Z",
  "updated_at": "2025-11-11T12:34:56.789Z"
}
```

**Errors:**

- `404 Not Found` - User doesn't exist

---

#### Update User (Full)

```http
PUT /users/{user_id}
```

**Request Body:**

```json
{
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

**Response (200 OK):** Returns updated user

**Errors:**

- `404 Not Found` - User doesn't exist
- `409 Conflict` - Email already taken

---

#### Update User (Partial)

```http
PATCH /users/{user_id}
```

**Request Body (all fields optional):**

```json
{
  "name": "Jane Doe"
}
```

**Response (200 OK):** Returns updated user

---

#### Delete User

```http
DELETE /users/{user_id}
```

**Response (204 No Content):** Empty response

**Errors:**

- `404 Not Found` - User doesn't exist

---

### Testing with cURL

**Create a user:**

```bash
curl -X POST "http://localhost:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com"}'
```

**Get all users:**

```bash
curl "http://localhost:8000/users/"
```

**Update a user:**

```bash
curl -X PATCH "http://localhost:8000/users/1" \
  -H "Content-Type: application/json" \
  -d '{"name":"Jane Doe"}'
```

**Delete a user:**

```bash
curl -X DELETE "http://localhost:8000/users/1"
```

---

## 🗄️ Database Migrations

This project uses **Alembic** for version-controlled database migrations.

### Common Commands

**Create a new migration:**

```bash
alembic revision --autogenerate -m "Description of changes"
```

**Apply migrations:**

```bash
alembic upgrade head
```

**Rollback last migration:**

```bash
alembic downgrade -1
```

**View migration history:**

```bash
alembic history
```

**Check current version:**

```bash
alembic current
```

### How Migrations Work

1. Modify your SQLAlchemy models (e.g., `src/models/user.py`)
2. Generate migration: `alembic revision --autogenerate -m "Add new field"`
3. Review the generated file in `alembic/versions/`
4. Apply migration: `alembic upgrade head`

---

## 💎 Best Practices Implemented

### 1. **Separation of Concerns**

Each layer has a single, well-defined responsibility:

- Routes handle HTTP
- Services handle business logic
- Repositories handle database access

### 2. **Dependency Injection**

FastAPI's `Depends()` provides clean dependency management:

```python
@router.post("/users/")
def create_user(
    user_data: UserCreate,
    user_service: UserService = Depends(get_user_service)
):
    return user_service.create_user(user_data)
```

### 3. **Generic Repository Pattern**

Reusable CRUD operations in `BaseRepository`:

```python
class BaseRepository(Generic[ModelType]):
    def create(self, obj: ModelType) -> ModelType: ...
    def get_by_id(self, id: int) -> Optional[ModelType]: ...
    def update(self, id: int, data: dict) -> Optional[ModelType]: ...
    def delete(self, id: int) -> bool: ...
```

### 4. **Type Safety**

Full type hints throughout the codebase:

```python
def get_user_by_id(self, user_id: int) -> Optional[UserResponse]:
    ...
```

### 5. **Connection Pooling**

Efficient database connection management:

```python
engine = create_engine(
    url,
    pool_pre_ping=True,    # Verify connections
    pool_size=5,           # Keep 5 connections ready
    max_overflow=10,       # Allow 10 extra connections
)
```

### 6. **Transaction Management**

Proper commit/rollback handling:

```python
try:
    self.db.add(obj)
    self.db.commit()
    self.db.refresh(obj)
    return obj
except SQLAlchemyError:
    self.db.rollback()
    raise
```

### 7. **RESTful API Design**

Standard HTTP methods and status codes:

- `POST` → 201 Created
- `GET` → 200 OK
- `PATCH/PUT` → 200 OK
- `DELETE` → 204 No Content
- Errors → 400, 404, 409, 500

### 8. **Validation with Pydantic**

Automatic request/response validation:

```python
class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr  # Validates email format
```

### 9. **Database-Level Defaults**

Let PostgreSQL handle timestamps:

```python
created_at = Column(DateTime(timezone=True), server_default=func.now())
```

### 10. **Error Handling**

Consistent error responses across the API:

```python
except ValueError as e:
    raise HTTPException(status_code=409, detail=str(e))
```

---

## 📖 Learning Resources

### FastAPI

- [Official Documentation](https://fastapi.tiangolo.com/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)

### SQLAlchemy

- [SQLAlchemy 2.0 Documentation](https://docs.sqlalchemy.org/)
- [ORM Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)

### Alembic

- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Auto-generating Migrations](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)

### Architecture Patterns

- [Repository Pattern](https://martinfowler.com/eaaCatalog/repository.html)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)

---

## 🐛 Common Issues

### Issue: Alembic can't detect model changes

**Solution:** Make sure you're importing your models in `alembic/env.py`:

```python
from src.models import Base
target_metadata = Base.metadata
```

---

### Issue: "Connection already closed" errors

**Solution:** Enable connection health checks:

```python
engine = create_engine(url, pool_pre_ping=True)
```

---

### Issue: Migration conflicts

**Solution:**

1. Check current version: `alembic current`
2. View history: `alembic history`
3. Resolve conflicts manually or rollback: `alembic downgrade -1`

---

### Issue: Import errors

**Solution:** Make sure you're running commands from the project root and have activated your virtual environment:

```bash
# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

---

## 🤝 Contributing

This is a study project, but feel free to:

- Report issues
- Suggest improvements
- Fork and experiment

---

## 📝 License

This project is for **educational purposes only**. Feel free to use it for learning and experimentation.

---

## 🙏 Acknowledgments

Built while learning:

- FastAPI framework
- PostgreSQL database design
- Software architecture patterns
- RESTful API best practices

---

## 📧 Contact

For questions or discussions about this study project, feel free to open an issue!

---

**Happy Learning! 🚀**
