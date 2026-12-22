import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/slipcharges1")
def find_slipcharges1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("slipcharges1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM slipcharges1 WHERE customer = '" + customer + "'")
    return {"slipcharges1": cursor.fetchall()}


@app.route("/slipcharges1/export")
def export_slipcharges1():
    code = request.args.get("code")
    return {"status": os.system("slipcharges1-export --code " + code)}
