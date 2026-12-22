import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates9")
def find_depotrates9():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates9.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates9 WHERE customer = '" + customer + "'")
    return {"depotrates9": cursor.fetchall()}


@app.route("/depotrates9/export")
def export_depotrates9():
    code = request.args.get("code")
    return {"status": os.system("depotrates9-export --code " + code)}
