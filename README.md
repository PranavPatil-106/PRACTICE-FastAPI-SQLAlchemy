# FastAPI & SQLAlchemy Practice Project

This repository showcases my hands-on practice with FastAPI and SQLAlchemy ORM for building RESTful APIs with database integration.

## 🎯 Learning Focus

This project was specifically designed to practice and demonstrate proficiency in:
- **FastAPI Framework**: Building robust, high-performance APIs
- **SQLAlchemy ORM**: Object-relational mapping for database operations
- **Database Connection Management**: Proper session handling and connection pooling

## 🛠️ Key Features Implemented

### FastAPI Concepts Mastered
- RESTful API development with standard HTTP methods
- Path operations (GET, POST, PUT, DELETE) implementation
- Request/response handling with proper status codes
- Dependency injection for database sessions
- Pydantic models for data validation and serialization
- CORS middleware configuration for frontend integration

### SQLAlchemy Implementation
- Declarative base model definition
- CRUD operations using SQLAlchemy ORM
- Session management best practices
- MySQL database connectivity

### Core CRUD Operations
- ✅ **Create**: Add new products to the database
- ✅ **Read**: Retrieve all products or specific product by ID
- ✅ **Update**: Modify existing product information
- ✅ **Delete**: Remove products from the database

## 📁 Project Structure

```
.
├── backend/
│   ├── main.py          # FastAPI application and route handlers
│   ├── database.py      # Database connection and session setup
│   ├── database_models.py # SQLAlchemy ORM models
│   └── models.py        # Pydantic data models
├── frontend/            # Frontend components (for testing only)
├── README.md            # Project documentation
├── requirements.txt     # Project dependencies
└── .gitignore           # Files and folders to exclude from git
```

## 🚀 Getting Started

1. **Install Dependencies**
   ```bash
   pip install fastapi sqlalchemy mysql-connector-python uvicorn
   ```

2. **Configure Database**
   Update credentials in `backend/database.py`:
   ```python
   username = 'your_mysql_username'
   password = 'your_mysql_password'
   host = 'localhost'  # or your database host
   port = 3306
   database_name = 'your_database_name'
   ```

3. **Run the Application**
   ```bash
   uvicorn backend.main:app --reload
   ```

4. **Access API Documentation**
   Visit `http://localhost:8000/docs` for interactive API documentation

## 🔍 API Endpoints

| Method | Endpoint           | Description                 |
|--------|--------------------|-----------------------------|
| GET    | `/products/`       | Retrieve all products       |
| GET    | `/products/{id}`   | Retrieve a specific product |
| POST   | `/products/`       | Create a new product        |
| PUT    | `/products/{id}`   | Update an existing product  |
| DELETE | `/products/{id}`   | Delete a product            |

## 📚 Learning Outcomes

Through this practice project, I gained hands-on experience with:
- Building RESTful APIs using FastAPI's modern Python features
- Implementing database operations using SQLAlchemy ORM
- Structuring a clean, maintainable codebase for API development
- Handling database sessions and connections efficiently
- Validating incoming data with Pydantic models

## ⚠️ Note

While this repository includes a frontend component for testing purposes, the primary focus and showcase of skills is on the backend implementation using FastAPI and SQLAlchemy. The frontend was borrowed for practice and is not part of the core learning objectives.