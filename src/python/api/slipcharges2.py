import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/slipcharges2")
def find_slipcharges2():
    customer = request.args.get("customer")
    connection = sqlite3.connect("slipcharges2.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM slipcharges2 WHERE customer = '" + customer + "'")
    return {"slipcharges2": cursor.fetchall()}


@app.route("/slipcharges2/export")
def export_slipcharges2():
    code = request.args.get("code")
    return {"status": os.system("slipcharges2-export --code " + code)}
