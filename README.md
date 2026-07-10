# Subscription & Membership Management System

A FastAPI-based backend application for managing members, subscriptions, payments, authentication, and reports with JWT authentication and role-based authorization.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Authentication
- Password Hashing using Passlib
- Role-Based Authorization (Admin & Member)

### Member Management
- Create Member
- View All Members
- View Member by ID
- Update Member
- Delete Member
- Unique Email Validation

### Subscription Management
- Create Subscription
- View All Subscriptions
- View Subscription by ID
- Update Subscription

### Business Rules
- One member can have multiple subscriptions.
- Only one active subscription per member.
- End date must be greater than the start date.
- Expired subscriptions cannot be updated.

### Payment Management
- Create Payment
- View All Payments
- View Payments by Member
- Members can view only their own payment history.

### Reports & Search
- View Active Subscriptions
- Search Members by Name or Email
- Filter Subscriptions by Status
- Pagination Support

### Security
- JWT Authentication
- Password Hashing
- Admin Authorization
- Member Authorization
- Members can access only their own subscriptions and payments.

---

## Technology Stack

- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Passlib (bcrypt)
- Uvicorn
- Pytest

---

## Project Structure

```
subscription_membership_management_system/
│
├── routers/
│   ├── auth.py
│   ├── members.py
│   ├── subscriptions.py
│   ├── payments.py
│   └── reports.py
│
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   ├── test_members.py
│   ├── test_subscriptions.py
│   ├── test_payments.py
│   └── test_reports.py
│
├── auth.py
├── crud.py
├── database.py
├── dependencies.py
├── main.py
├── models.py
├── schemas.py
├── utils.py
├── requirements.txt
├── membership.db
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/subscription_membership_management_system.git

cd subscription_membership_management_system
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run the Application

```bash
uvicorn main:app --reload
```

Server

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Authentication APIs

| Method | Endpoint |
|---------|----------|
| POST | /auth/register |
| POST | /auth/login |

---

## Member APIs

| Method | Endpoint |
|---------|----------|
| POST | /members |
| GET | /members |
| GET | /members/{id} |
| PUT | /members/{id} |
| DELETE | /members/{id} |

---

## Subscription APIs

| Method | Endpoint |
|---------|----------|
| POST | /subscriptions |
| GET | /subscriptions |
| GET | /subscriptions/my |
| GET | /subscriptions/{id} |
| PUT | /subscriptions/{id} |

---

## Payment APIs

| Method | Endpoint |
|---------|----------|
| POST | /payments |
| GET | /payments |
| GET | /payments/my |
| GET | /payments/member/{member_id} |

---

## Reports APIs

| Method | Endpoint |
|---------|----------|
| GET | /reports/active-subscriptions |
| GET | /reports/search-members |
| GET | /reports/filter-subscriptions |
| GET | /reports/subscriptions |

---

## Business Rules

- One member can have multiple subscriptions.
- Only one active subscription is allowed per member.
- End date must be greater than the start date.
- Expired subscriptions cannot be updated.
- Email must be unique.
- Payment amount must be greater than zero.
- Admin can manage all modules.
- Members can access only their own subscriptions and payment history.

---

## Running Tests

Run all test cases:

```bash
pytest
```

Example Output

```
============================= test session starts =============================

tests/test_auth.py
tests/test_members.py
tests/test_subscriptions.py
tests/test_payments.py
tests/test_reports.py

========================== All Tests Passed ==========================
```

---

## Screenshots

Include the following screenshots before submission:

- Swagger UI
- User Registration
- User Login
- Member CRUD
- Subscription CRUD
- Payment APIs
- Reports APIs
- Pytest Results

---

## Future Enhancements

- Email Notifications
- Membership Renewal Reminder
- Dashboard Analytics
- Export Reports to Excel/PDF
- PostgreSQL Support
- Docker Deployment

---

## Author

**Srikanth Bethamcharla**

---

## License

This project is developed for educational and learning purposes.
