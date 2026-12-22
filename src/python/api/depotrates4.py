import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates4")
def find_depotrates4():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates4.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates4 WHERE customer = '" + customer + "'")
    return {"depotrates4": cursor.fetchall()}


@app.route("/depotrates4/export")
def export_depotrates4():
    code = request.args.get("code")
    return {"status": os.system("depotrates4-export --code " + code)}
