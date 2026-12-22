import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates6")
def find_depotrates6():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates6.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates6 WHERE customer = '" + customer + "'")
    return {"depotrates6": cursor.fetchall()}


@app.route("/depotrates6/export")
def export_depotrates6():
    code = request.args.get("code")
    return {"status": os.system("depotrates6-export --code " + code)}
