# AgencyFlow Backend

Professional FastAPI backend for a marketing agency management platform with role-based access control, JWT authentication, and PostgreSQL database.

## Features

✅ **Clean Architecture** - Organized code structure with separation of concerns  
✅ **PostgreSQL/Supabase** - Production-ready database with SQLAlchemy ORM  
✅ **JWT Authentication** - Secure token-based authentication  
✅ **Bcrypt Hashing** - Strong password encryption  
✅ **Role-Based Access** - Support for multiple user roles (client, manager, workers, admin)  
✅ **Type Safety** - Pydantic schemas for request/response validation  
✅ **Database Migrations** - Alembic for version-controlled schema changes  
✅ **API Documentation** - Auto-generated OpenAPI/Swagger docs  

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── config.py            # Settings and environment variables
│   ├── database.py          # Database connection and session
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── user.py          # User model with roles
│   ├── schemas/             # Pydantic schemas
│   │   ├── __init__.py
│   │   ├── user.py          # User schemas (create, login, response)
│   │   └── token.py         # Token schemas
│   ├── routes/              # API endpoints
│   │   ├── __init__.py
│   │   ├── auth.py          # Registration and login
│   │   └── users.py         # User management
│   └── utils/               # Utilities
│       ├── __init__.py
│       └── security.py      # Password hashing, JWT, auth dependencies
├── alembic/                 # Database migrations
│   ├── env.py
│   └── script.py.mako
├── .env                     # Environment variables (create from .env.example)
├── .env.example             # Environment variables template
├── .gitignore
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
└── README.md
```

## User Roles

The system supports the following roles:

- **client** - Agency clients
- **manager** - Project managers
- **designer** - Design workers
- **video_editor** - Video editing workers
- **text_editor** - Content writing workers
- **admin** - System administrators

## Setup Instructions

### 1. Prerequisites

- Python 3.9+
- PostgreSQL database (or Supabase account)
- pip and virtualenv

### 2. Clone and Navigate

```bash
cd backend
```

### 3. Create Virtual Environment

```bash
# The venv folder already exists, activate it:
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file from the template:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
# For local PostgreSQL
DATABASE_URL=postgresql://user:password@localhost:5432/agencyflow

# OR for Supabase
DATABASE_URL=postgresql://postgres:your-password@db.your-project.supabase.co:5432/postgres

# JWT Configuration (CHANGE THE SECRET KEY!)
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
PROJECT_NAME=AgencyFlow
VERSION=1.0.0
DEBUG=True
```

**⚠️ IMPORTANT:** Generate a secure SECRET_KEY for production:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 6. Initialize Database

#### Option A: Auto-create tables (for development)

The application will automatically create tables on startup.

#### Option B: Use Alembic migrations (recommended for production)

```bash
# Initialize Alembic (if not already initialized)
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 7. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Authentication

#### Register a New User

```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "johndoe",
  "password": "SecurePass123",
  "full_name": "John Doe",
  "role": "client"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "johndoe",
  "full_name": "John Doe",
  "role": "client",
  "is_active": true,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

#### Login

```http
POST /api/v1/auth/login
Content-Type: application/x-www-form-urlencoded

username=user@example.com&password=SecurePass123
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "role": "client"
}
```

### Users

#### Get Current User

```http
GET /api/v1/users/me
Authorization: Bearer <token>
```

#### Get All Users (Admin/Manager only)

```http
GET /api/v1/users?skip=0&limit=100
Authorization: Bearer <token>
```

#### Get User by ID

```http
GET /api/v1/users/{user_id}
Authorization: Bearer <token>
```

## Password Requirements

Passwords must meet the following criteria:
- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit

## Role-Based Access Control

The system includes role-based authorization examples:

- **All authenticated users** can view their own profile
- **Admin and Manager** can view all users
- **Admin and Manager** can view any user profile
- **Regular users** can only view their own profile

## Security Features

1. **Password Hashing** - Bcrypt with salt
2. **JWT Tokens** - Secure token-based authentication
3. **Role Embedding** - User role included in JWT payload
4. **Token Expiration** - Configurable token lifetime
5. **Input Validation** - Pydantic schema validation
6. **SQL Injection Protection** - SQLAlchemy ORM parameterization

## Database Migrations

Create a new migration after model changes:

```bash
alembic revision --autogenerate -m "Description of changes"
```

Apply migrations:

```bash
alembic upgrade head
```

Rollback last migration:

```bash
alembic downgrade -1
```

## Environment Variables Reference

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | Required |
| `SECRET_KEY` | JWT signing key | Required |
| `ALGORITHM` | JWT algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | `30` |
| `PROJECT_NAME` | API project name | `AgencyFlow` |
| `VERSION` | API version | `1.0.0` |
| `DEBUG` | Debug mode | `False` |

## Production Deployment Checklist

- [ ] Set a strong `SECRET_KEY` (use `secrets.token_urlsafe(32)`)
- [ ] Set `DEBUG=False`
- [ ] Configure proper CORS origins in `main.py`
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS/TLS
- [ ] Set up database backups
- [ ] Configure rate limiting
- [ ] Set up logging and monitoring
- [ ] Use a production WSGI server (Gunicorn + Uvicorn)
- [ ] Implement database connection pooling
- [ ] Add input sanitization for user-generated content

## Testing

Run the application and test endpoints using:

- **Swagger UI**: http://localhost:8000/docs
- **cURL**: See API Endpoints section
- **Postman**: Import OpenAPI schema from `/openapi.json`

## Tech Stack

- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Relational database
- **Pydantic** - Data validation
- **python-jose** - JWT implementation
- **passlib** - Password hashing
- **Alembic** - Database migrations
- **Uvicorn** - ASGI server

## License

Proprietary - AgencyFlow Platform

## Support

For issues or questions, contact the development team.
