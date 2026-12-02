import sqlite3
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from database import create_connection,create_table,insert_employee,  get_employee as fetch_employee, get_all_employees,update_employee, partial_update_employee, delete_employee, get_employees_by_department
app = FastAPI()
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
create_table()
@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}




@app.get("/employees/{employee_id}")
def read_employee(employee_id: int):

    employee = fetch_employee(employee_id)

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "id": employee[0],
        "name": employee[1],
        "department": employee[2],
        "salary": employee[3]
    }


@app.get("/employees")
def read_all_employees(department: str = None):

    if department:
        employees = get_employees_by_department(department)
    else:
        employees = get_all_employees()

    result = []

    for employee in employees:
        result.append({
            "id": employee[0],
            "name": employee[1],
            "department": employee[2],
            "salary": employee[3]
        })

    return result
from pydantic import BaseModel, Field

class Employee(BaseModel):
    id: int = Field(gt=0)
    name: str = Field(min_length=2)
    department: str = Field(min_length=2)
    salary: float = Field(gt=0)
class EmployeeUpdate(BaseModel):
    name: str | None = None
    department: str | None = None
    salary: float | None = None


@app.post("/employees", status_code=201)
def create_employee(employee: Employee):

    try:
        insert_employee(employee)

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )

    return {
        "message": "Employee created successfully",
        "employee": employee
    }
@app.put("/employees/{employee_id}")
def update_employee_details(employee_id: int, employee: Employee):

    rows_updated = update_employee(employee_id, employee)

    if rows_updated == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "message": "Employee updated successfully",
        "employee_id": employee_id,
        "updated_employee": employee
    }

@app.patch("/employees/{employee_id}")
def patch_employee_details(employee_id: int, employee: EmployeeUpdate):

    updated_fields = employee.model_dump(exclude_unset=True)

    rows_updated = partial_update_employee(employee_id, updated_fields)

    if rows_updated == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee not found or no fields provided"
        )

    return {
        "message": "Employee partially updated successfully",
        "employee_id": employee_id,
        "updated_fields": updated_fields
    }

@app.delete("/employees/{employee_id}")
def remove_employee(employee_id: int):

    rows_deleted = delete_employee(employee_id)

    if rows_deleted == 0:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return {
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }

