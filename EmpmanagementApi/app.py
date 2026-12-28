
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "employees.db"


# Database connection
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create employees table
def init_db():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            position TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home API
@app.get('/')
def home():
    return jsonify({
        "message": "Welcome to the Employee Management API!",
        "application": "Emp Management Api",
        "version": "1.0.0"
    })


# Get all employees
@app.get('/employees')
def get_employees():

    conn = get_db_connection()

    employees = conn.execute(
        "SELECT * FROM employees"
    ).fetchall()

    conn.close()

    return jsonify([dict(emp) for emp in employees]), 200


# Add a new employee
@app.post('/employees')
def add_employee():

    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    name = data.get("name")
    position = data.get("position")

    if not name or not position:
        return jsonify({
            "error": "Name and position are required"
        }), 400

    conn = get_db_connection()

    cursor = conn.execute(
        "INSERT INTO employees (name, position) VALUES (?, ?)",
        (name, position)
    )

    conn.commit()

    employee_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "message": "Employee added successfully",
        "employee": {
            "id": employee_id,
            "name": name,
            "position": position
        }
    }), 201


# Get employee by ID
@app.get('/employees/<int:employee_id>')
def get_employee(employee_id):

    conn = get_db_connection()

    employee = conn.execute(
        "SELECT * FROM employees WHERE id = ?",
        (employee_id,)
    ).fetchone()

    conn.close()

    if employee:
        return jsonify(dict(employee)), 200

    return jsonify({
        "error": "Employee not found"
    }), 404

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
