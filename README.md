# MiniRewardService

MiniRewardServices is a REST API built with FastAPI for managing users and reward transactions.

The system allows users to register, authenticate securely, earn reward points based on transaction amounts, and view their accumulated reward points.

## Project Overview

The application demonstrates a backend reward system using:

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT authentication
- Password hashing
- Pytest

The project follows a modular structure that separates API routes, business logic, database models, security, and testing.

## Main Features

- User registration
- Secure password hashing
- User login
- JWT authentication
- Protected API endpoints
- Reward point calculation
- Reward transaction storage
- User reward point balance
- Input validation
- Error handling
- Automated API and service tests


## Features

- User registration
- Secure password hashing
- User login
- JWT authentication
- Reward earning
- Automatic reward point calculation
- User points balance
- Authentication and authorization
- Duplicate email protection
- Input validation
- Automated API and service tests
- PostgreSQL database

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- JWT
- Passlib
- Pytest
- Swagger/OpenAPI

## Project Structure

```text
MiniRewardServices/
│
├── app/
│   ├── api/
│   │   ├── auth.py
│   │   ├── users.py
│   │   └── rewards.py
│   │
│   ├── application/
│   │   └── reward_service.py
│   │
│   ├── core/
│   │   ├── database.py
│   │   ├── security.py
│   │   └── test_database.py
│   │
│   └── domain/
│       ├── user.py
│       └── reward_transaction.py
│
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   └── test_reward_service.py
│
├── main.py
├── pytest.ini
├── requirements.txt
└── README.md

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/login` | Authenticate a user and receive an access token |

### Users

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users` | Create a new user |
| GET | `/users/{user_id}/points` | Get the total reward points for a user |

### Rewards

| Method | Endpoint | Description |
|---|---|---|
| POST | `/rewards/earn` | Earn reward points for the authenticated user |

## Authentication

Protected endpoints require a JWT access token.

After logging in through:

`POST /auth/login`

the API returns an access token.

The token should be supplied in the request header:

```text
Authorization: Bearer <access_token>


## Authentication

MiniRewardServices uses JWT (JSON Web Token) authentication to protect secured endpoints.

### Login

Users can log in using:

POST `/auth/login`

Example request:

```json
{
    "email": "user@example.com",
    "password": "Password123"
}


Then add this section underneath:

```markdown
## Reward System

The reward system calculates points based on the amount of a reward transaction.

For example:

| Transaction Amount | Points Earned |
|---:|---:|
| 100 | 1000 |

Reward transactions are stored in the database and can be used to calculate the user's total accumulated points.

## Validation and Error Handling

The API validates incoming requests and returns appropriate HTTP status codes.

Common responses include:

- `200` – Request successful
- `401` – Authentication failed or required
- `403` – Access forbidden
- `404` – Resource not found
- `409` – Duplicate user
- `422` – Invalid request data

Examples of validation include:

- Valid email addresses are required.
- Passwords are required when creating a user.
- Reward amounts must be greater than zero.
- Duplicate email addresses are rejected.
- Non-existent users return an appropriate error.
- Invalid login credentials are rejected.