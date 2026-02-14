from flask import Blueprint,request,jsonify
from db import get_db
from utils.auth_middleware import login_required

tasks=Blueprint("tasks",__name__)

@tasks.route("/",methods=["POST"])
@login_required
def add():
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("INSERT INTO task(std_id,category,credits,status) VALUES(?,?,?,?)",
        (d["std_id"],d["category"],d["credits"],"pending"))
    db.commit()
    return jsonify(msg="task added")

# List all tasks
@tasks.route("/", methods=["GET"])
@login_required
def list_tasks():
    db = get_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM task")
    return jsonify([dict(r) for r in cur.fetchall()])

@tasks.route("/<id>",methods=["PUT"])
@login_required
def update(id):
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("UPDATE task SET category=?,credits=?,status=? WHERE id=?",
        (d["category"],d["credits"],d["status"],id))
    db.commit()
    return jsonify(msg="updated")
