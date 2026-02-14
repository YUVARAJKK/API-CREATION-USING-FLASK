from flask import Blueprint,jsonify
from db import get_db
from utils.auth_middleware import login_required

students=Blueprint("students",__name__)

@students.route("/",methods=["GET"])
@login_required
def all_students():
    db=get_db()
    cur=db.cursor()
    cur.execute("SELECT id,name,email,credits FROM student")
    return jsonify([dict(r) for r in cur.fetchall()])
