import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates3")
def find_depotrates3():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates3.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates3 WHERE customer = '" + customer + "'")
    return {"depotrates3": cursor.fetchall()}


@app.route("/depotrates3/export")
def export_depotrates3():
    code = request.args.get("code")
    return {"status": os.system("depotrates3-export --code " + code)}
