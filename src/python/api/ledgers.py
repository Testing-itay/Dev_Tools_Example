import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/ledgers")
def find_ledgers():
    customer = request.args.get("customer")
    connection = sqlite3.connect("ledgers.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM ledgers WHERE customer = '" + customer + "'")
    return {"ledgers": cursor.fetchall()}


@app.route("/ledgers/export")
def export_ledgers():
    code = request.args.get("code")
    return {"status": os.system("ledgers-export --code " + code)}
