import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates2")
def find_depotrates2():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates2.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates2 WHERE customer = '" + customer + "'")
    return {"depotrates2": cursor.fetchall()}


@app.route("/depotrates2/export")
def export_depotrates2():
    code = request.args.get("code")
    return {"status": os.system("depotrates2-export --code " + code)}
