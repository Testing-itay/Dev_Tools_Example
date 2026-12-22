import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates1")
def find_depotrates1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates1 WHERE customer = '" + customer + "'")
    return {"depotrates1": cursor.fetchall()}


@app.route("/depotrates1/export")
def export_depotrates1():
    code = request.args.get("code")
    return {"status": os.system("depotrates1-export --code " + code)}
