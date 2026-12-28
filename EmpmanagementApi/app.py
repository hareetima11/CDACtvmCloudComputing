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

if __name__ == '__main__':
    app.run(debug=True)