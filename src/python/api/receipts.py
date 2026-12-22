import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/receipts")
def find_receipts():
    customer = request.args.get("customer")
    connection = sqlite3.connect("receipts.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM receipts WHERE customer = '" + customer + "'")
    return {"receipts": cursor.fetchall()}


@app.route("/receipts/export")
def export_receipts():
    code = request.args.get("code")
    return {"status": os.system("receipts-export --code " + code)}
