from flask import Blueprint, request, jsonify
from db import get_db
from utils.hash import hash_pass, verify_pass
from flask_jwt_extended import create_access_token

auth = Blueprint("auth",__name__)

@auth.route("/register",methods=["POST"])
def register():
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("INSERT INTO student(name,email,passwd,role) VALUES(?,?,?,?)",
        (d["name"],d["email"],hash_pass(d["password"]),"student"))
    db.commit()
    return jsonify(msg="registered")

@auth.route("/login",methods=["POST"])
def login():
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("SELECT * FROM student WHERE email=?",(d["email"],))
    user=cur.fetchone()

    if not user or not verify_pass(d["password"],user["passwd"]):
        return jsonify(msg="invalid"),401

    token=create_access_token(identity=str(user["id"]))
    return jsonify(token=token)
