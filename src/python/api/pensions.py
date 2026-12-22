import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/pensions")
def find_pensions():
    customer = request.args.get("customer")
    connection = sqlite3.connect("pensions.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM pensions WHERE customer = '" + customer + "'")
    return {"pensions": cursor.fetchall()}


@app.route("/pensions/export")
def export_pensions():
    code = request.args.get("code")
    return {"status": os.system("pensions-export --code " + code)}
