# Student Admission Management API

A REST API for managing student admission records, built using Python, FastAPI, Pydantic, SQLAlchemy and SQLite.

## Technologies Used
- Python 3.12+
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Uvicorn

## Features
- Create a new student record
- Retrieve all student records
- Retrieve a student by ID
- Update student details
- Delete a student record
- Prevent duplicate email addresses
- Validate email and phone number
- Validate mandatory fields and academic year
- View student statistics by course and year

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students/` | Create a student |
| GET | `/students/` | Get all students |
| GET | `/students/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update student |
| DELETE | `/students/{student_id}` | Delete student |
| GET | `/students/statistics` | Get student statistics |

## Project Structure

```text
Student_Admission_API/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── repository.py
│   └── routes.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder:

```bash
cd Student_Admission_API
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Database

The application uses SQLite to store student admission records. SQLAlchemy is used for database operations.

## Author

Student Admission Management API Project