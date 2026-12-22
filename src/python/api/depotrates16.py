import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates16")
def find_depotrates16():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates16.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates16 WHERE customer = '" + customer + "'")
    return {"depotrates16": cursor.fetchall()}


@app.route("/depotrates16/export")
def export_depotrates16():
    code = request.args.get("code")
    return {"status": os.system("depotrates16-export --code " + code)}
