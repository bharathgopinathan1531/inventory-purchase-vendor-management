# Inventory Purchase & Vendor Management System

## Project Overview

A FastAPI-based backend application for managing Vendors and Purchase Orders with JWT Authentication, Role-Based Access Control, Reports, Search, Pagination, and Business Validations.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Authentication

### Vendor Management
- Create Vendor
- View Vendors
- Update Vendor
- Soft Delete Vendor
- Unique Vendor Email Validation

### Purchase Order Management
- Create Purchase Orders
- Update Purchase Orders
- View Purchase Orders
- Purchase History by Vendor
- Filter by Status
- Search by Product Name
- Pagination

### Business Rules
- One vendor can have multiple purchase orders
- Purchase orders cannot be created for inactive vendors
- Total amount calculated automatically
- Received orders cannot be edited
- Quantity must be greater than 0
- Unit price must be greater than 0

### Testing
- Pytest Test Cases
- Authentication Tests
- Vendor Tests
- Purchase Order Tests

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Pytest
- Uvicorn

---

## Installation

```bash
git clone <repository_url>

cd inventory_purchase_vendor_management

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Run Server

```bash
uvicorn app.main:app --reload
```

Swagger

```
http://127.0.0.1:8000/docs
```

Run Tests

```bash
pytest -v
```

---

## Project Structure

```
app/
│
├── auth/
├── routes/
├── services/
├── tests/
├── database.py
├── dependencies.py
├── models.py
├── schemas.py
└── main.py
```

---

## Author

**Bharath G**