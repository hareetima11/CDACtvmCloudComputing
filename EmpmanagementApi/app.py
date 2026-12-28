from flask import Flask

app = Flask(__name__)

@app.get('/')
def home():
    return {
        "message": "Welcome to the Employee Management API!",
        "application": "Emp Management Api",
        "version": "1.0.0"
    }

employees = [
    {"id": 1, "name": "John Doe", "position": "Software Engineer"},
    {"id": 2, "name": "Jane Smith", "position": "Project Manager"},
    {"id": 3, "name": "Alice Johnson", "position": "Data Analyst"}
]

def home():
    return {
        "message": "Welcome to the Employee Management API!",
        "application": "Emp Management Api",
        "version": "1.0.0"
    }

@app.get('/employees')
def get_employees():
    return employees, 200

@app.get('/employees/<int:employee_id>')
def get_employee(employee_id):
    employee = next((emp for emp in employees if emp["id"] == employee_id), None)
    if employee:
        return employee, 200
    else:
        return {"error": "Employee not found"}, 404

if __name__ == '__main__':
    app.run(debug=True)