# Quiz Management System

A modern Backend application built with **FastAPI** for managing online quiz competitions.

The project provides a complete RESTful API that allows administrators to manage users, teams, contests, questions, options, answer submissions, and scoring.

The application follows a layered architecture and uses PostgreSQL as the primary database while implementing secure authentication with JWT.

---
## API Preview

![Swagger Documentation](images/swagger.png)

---

## Features

- User Authentication (JWT)
- User Management
- Team Management
- Contest Management
- Question Management
- Multiple Choice Options
- Answer Submission
- Automatic Score Calculation
- Judge Scoring
- PostgreSQL Database
- SQLAlchemy ORM
- RESTful API
- Swagger API Documentation
- Layered Architecture
- CRUD Operations

---

## Technologies

| Category | Technologies |
|----------|--------------|
| Language | Python |
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT + OAuth2 |
| API Documentation | Swagger (OpenAPI) |
| Migration | Alembic |
| Version Control | Git & GitHub |

---
## Project Architecture

The project is designed using a layered architecture to improve maintainability, readability, and scalability.

```
Client
   │
   ▼
FastAPI Routers
   │
   ▼
Business Logic
   │
   ▼
Database Layer
   │
   ▼
PostgreSQL
```

The application separates routing, business logic, schemas, models, and database access into independent layers.

---

## Project Structure

```
quiz_project/
│
├── app/
│   ├── api/
│   │   ├── routes/
│   │   └── deps.py
│   │
│   ├── database/
│   │   └── session.py
│   │
│   ├── models/
│   │
│   ├── schemas/
│   │
│   ├── security/
│   │
│   ├── main.py
│   │
│   └── config.py
│
├── requirements.txt
│
└── README.md
```

---

## Database Design

The system stores data in PostgreSQL.

Main entities include:

- Users
- Teams
- Contests
- Questions
- Options
- Submissions
- Submission History
- Judge Scores

Relationships are implemented using SQLAlchemy ORM.

---

## API Documentation

Interactive API documentation is available through Swagger UI.

```
http://127.0.0.1:8000/docs
```

The API supports all CRUD operations for the main entities.
---

# Future Improvements

The project is designed to be scalable and can be extended with additional features such as:

- Docker Support
- Unit Testing
- CI/CD Pipeline
- Email Verification
- Password Reset
- Leaderboard
- Live Quiz Support
- WebSocket Integration
- Redis Caching
- Role-Based Access Control (RBAC)
- Performance Optimization
- Logging & Monitoring

---

# Learning Outcomes

During the development of this project, I gained practical experience in:

- Designing RESTful APIs
- FastAPI Framework
- SQLAlchemy ORM
- PostgreSQL Database Design
- JWT Authentication
- CRUD Operations
- Layered Architecture
- API Testing with Swagger
- Git & GitHub Workflow
- Backend Project Organization
- Debugging and Problem Solving

---

# Author

**Elham Jalilian**

Backend Developer

GitHub:
https://github.com/elhamjln

Email:

elhamjln1372@gmail.com

---

# License

This project is licensed under the MIT License.

Feel free to use, modify, and contribute.

---

⭐ If you found this project useful, consider giving it a Star on GitHub.
