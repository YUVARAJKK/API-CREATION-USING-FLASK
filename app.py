from flask import Flask
from flask_jwt_extended import JWTManager
from models import create_tables

from routes.auth import auth
from routes.students import students
from routes.skills import skills
from routes.tasks import tasks
from routes.transactions import txn

app=Flask(__name__)
app.config["JWT_SECRET_KEY"]="secretkey"

JWTManager(app)

create_tables()

app.register_blueprint(auth,url_prefix="/api/auth")
app.register_blueprint(students,url_prefix="/api/students")
app.register_blueprint(skills,url_prefix="/api/skills")
app.register_blueprint(tasks,url_prefix="/api/tasks")

app.register_blueprint(txn,url_prefix="/api/transactions")

# Default root route for helpful message
@app.route("/")
def index():
    return {
        "message": "Welcome to the API. See /api/auth, /api/students, /api/skills, /api/tasks, /api/transactions. Use correct HTTP methods and authentication where required."
    }, 200

# Custom 404 error handler
@app.errorhandler(404)
def not_found(e):
    return {
        "error": "Not Found",
        "message": "The requested URL was not found. Please check the path and method. See / for available endpoints."
    }, 404

# Custom 405 error handler
@app.errorhandler(405)
def method_not_allowed(e):
    return {
        "error": "Method Not Allowed",
        "message": "The method is not allowed for the requested URL. Please check the allowed HTTP methods for this endpoint."
    }, 405

if __name__=="__main__":
    app.run(debug=True)
