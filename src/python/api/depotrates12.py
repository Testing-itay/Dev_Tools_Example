import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates12")
def find_depotrates12():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates12.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates12 WHERE customer = '" + customer + "'")
    return {"depotrates12": cursor.fetchall()}


@app.route("/depotrates12/export")
def export_depotrates12():
    code = request.args.get("code")
    return {"status": os.system("depotrates12-export --code " + code)}
