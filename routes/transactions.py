from flask import Blueprint,request,jsonify
from db import get_db
from utils.auth_middleware import login_required

txn=Blueprint("txn",__name__)

@txn.route("/",methods=["POST"])
@login_required
def transfer():
    d=request.json
    db=get_db()
    cur=db.cursor()

    cur.execute("UPDATE student SET credits=credits-? WHERE id=?",(d["amount"],d["from"]))
    cur.execute("UPDATE student SET credits=credits+? WHERE id=?",(d["amount"],d["to"]))

    cur.execute("INSERT INTO transactions(from_user,to_user,k_id,type) VALUES(?,?,?,?)",
        (d["from"],d["to"],d["k_id"],"transfer"))

    db.commit()
    return jsonify(msg="done")
