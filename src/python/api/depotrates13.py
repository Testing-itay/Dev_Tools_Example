import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates13")
def find_depotrates13():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates13.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates13 WHERE customer = '" + customer + "'")
    return {"depotrates13": cursor.fetchall()}


@app.route("/depotrates13/export")
def export_depotrates13():
    code = request.args.get("code")
    return {"status": os.system("depotrates13-export --code " + code)}
