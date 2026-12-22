import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates14")
def find_depotrates14():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates14.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates14 WHERE customer = '" + customer + "'")
    return {"depotrates14": cursor.fetchall()}


@app.route("/depotrates14/export")
def export_depotrates14():
    code = request.args.get("code")
    return {"status": os.system("depotrates14-export --code " + code)}
