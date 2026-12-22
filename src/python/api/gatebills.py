import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/gatebills")
def find_gatebills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("gatebills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM gatebills WHERE customer = '" + customer + "'")
    return {"gatebills": cursor.fetchall()}


@app.route("/gatebills/export")
def export_gatebills():
    code = request.args.get("code")
    return {"status": os.system("gatebills-export --code " + code)}
