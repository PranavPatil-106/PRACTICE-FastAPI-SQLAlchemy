# FastAPI SQLAlchemy Practice Project

This repository contains a practice project focused on learning and implementing:
- FastAPI framework
- SQLAlchemy ORM
- Database connections and operations

## Project Overview

This is a simple product management API built with FastAPI and SQLAlchemy. The project demonstrates CRUD operations (Create, Read, Update, Delete) for managing product information in a database.

## Key Features Practiced

### FastAPI Concepts
- RESTful API development
- Path operations (GET, POST, PUT, DELETE)
- Request/response handling
- Dependency injection
- Pydantic models for data validation
- CORS middleware configuration

### SQLAlchemy Implementation
- Database model definition using declarative base
- ORM operations (query, add, commit, delete)
- Session management
- MySQL database connection

### Core Functionality
- Product listing with getAll endpoint
- Individual product retrieval by ID
- Product creation with validation
- Product updates
- Product deletion

## Technical Details

### Database Models
- `Product` model with fields: id, name, description, price, quantity
- MySQL database connection configured in `database.py`

### API Endpoints
- `GET /products/` - Retrieve all products
- `GET /products/{product_id}` - Retrieve a specific product
- `POST /products/` - Create a new product
- `PUT /products/{product_id}` - Update an existing product
- `DELETE /products/{product_id}` - Delete a product

## Setup Instructions

1. Install required dependencies:
   ```
   pip install fastapi sqlalchemy mysql-connector-python
   ```

2. Update database credentials in `database.py`:
   ```python
   username = 'your_mysql_username'
   password = 'your_mysql_password'
   host = 'localhost'
   port = 3306
   database_name = 'your_database_name'
   ```

3. Run the application:
   ```
   uvicorn main:app --reload
   ```

## Note

This project was created as a learning exercise to practice SQLAlchemy ORM and FastAPI concepts. The frontend component was borrowed from another source and is not part of this practice focus.