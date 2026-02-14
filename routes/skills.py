from flask import Blueprint,request,jsonify
from db import get_db
from utils.auth_middleware import login_required

skills=Blueprint("skills",__name__)

@skills.route("/",methods=["POST"])
@login_required
def add_skill():
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("INSERT INTO skill(usr_id,title,description,time) VALUES(?,?,?,?)",
        (d["usr_id"],d["title"],d["description"],d["time"]))
    db.commit()
    return jsonify(msg="skill added")

# List all skills
@skills.route("/", methods=["GET"])
@login_required
def list_skills():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM skill")
    return jsonify([dict(r) for r in cur.fetchall()])
