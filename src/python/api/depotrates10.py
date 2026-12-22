import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates10")
def find_depotrates10():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates10.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates10 WHERE customer = '" + customer + "'")
    return {"depotrates10": cursor.fetchall()}


@app.route("/depotrates10/export")
def export_depotrates10():
    code = request.args.get("code")
    return {"status": os.system("depotrates10-export --code " + code)}
