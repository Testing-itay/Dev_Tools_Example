import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates8")
def find_depotrates8():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates8.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates8 WHERE customer = '" + customer + "'")
    return {"depotrates8": cursor.fetchall()}


@app.route("/depotrates8/export")
def export_depotrates8():
    code = request.args.get("code")
    return {"status": os.system("depotrates8-export --code " + code)}
