# Employee Management REST API

A RESTful API built using Python, FastAPI, and SQLite to manage employee records.

## Technologies Used
- Python
- FastAPI
- SQLite
- Pydantic
- Swagger UI

## Features
- Create new employees
- Retrieve employee details
- Retrieve all employees
- Update employee information
- Partially update employee information
- Delete employee records
- Filter employees by department
- Validate employee input
- Handle duplicate employee IDs
- Handle HTTP errors

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| POST | /employees | Create employee |
| GET | /employees | Retrieve all employees |
| GET | /employees/{employee_id} | Retrieve one employee |
| PUT | /employees/{employee_id} | Update employee |
| PATCH | /employees/{employee_id} | Partially update employee |
| DELETE | /employees/{employee_id} | Delete employee |

## Installation and Setup

1. Clone the repository:

   https://github.com/BhagyashreeGY/employee-management-rest-api.git

2. Navigate to the project folder:

   cd employee-management-rest-api

3. Create a virtual environment:

   python -m venv venv

4. Activate the virtual environment:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   pip install -r requirements.txt

6. Run the application:

   fastapi dev main.py

## API Documentation

After starting the server, open:

http://127.0.0.1:8000/docs

Swagger UI provides interactive API documentation and testing.

## Database

SQLite is used to store employee records. The database and employees table are created automatically when the application starts.

## Author

Employee Management REST API Project
