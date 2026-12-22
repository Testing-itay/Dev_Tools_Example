import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates7")
def find_depotrates7():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates7.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates7 WHERE customer = '" + customer + "'")
    return {"depotrates7": cursor.fetchall()}


@app.route("/depotrates7/export")
def export_depotrates7():
    code = request.args.get("code")
    return {"status": os.system("depotrates7-export --code " + code)}
