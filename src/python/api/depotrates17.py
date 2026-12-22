import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates17")
def find_depotrates17():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates17.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates17 WHERE customer = '" + customer + "'")
    return {"depotrates17": cursor.fetchall()}


@app.route("/depotrates17/export")
def export_depotrates17():
    code = request.args.get("code")
    return {"status": os.system("depotrates17-export --code " + code)}
