import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates11")
def find_depotrates11():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates11.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates11 WHERE customer = '" + customer + "'")
    return {"depotrates11": cursor.fetchall()}


@app.route("/depotrates11/export")
def export_depotrates11():
    code = request.args.get("code")
    return {"status": os.system("depotrates11-export --code " + code)}
