# Job Portal Backend API (FastAPI + PostgreSQL + JWT)

A role-based Job Portal REST API built using FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication.

## Features

- JWT Authentication (Register/Login)
- Role Based Access (Admin/Recruiter/Candidate)
- Recruiter can create jobs
- Candidate can apply for jobs
- Recruiter can view applications & shortlist/reject
- Swagger API docs (/docs)

## Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- JWT (python-jose)
- Passlib bcrypt
- Postman for API testing

## Setup

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```
