from flask import Flask

app = Flask(__name__)
@app.route('/')
def home():
    return {
        "message": "Welcome to the Employee Management API!",
        "application": "Emp Management Api",
        "version": "1.0.0"
    }
if __name__ == '__main__':
    app.run(debug=True)