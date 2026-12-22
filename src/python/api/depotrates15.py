import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates15")
def find_depotrates15():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates15.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates15 WHERE customer = '" + customer + "'")
    return {"depotrates15": cursor.fetchall()}


@app.route("/depotrates15/export")
def export_depotrates15():
    code = request.args.get("code")
    return {"status": os.system("depotrates15-export --code " + code)}
