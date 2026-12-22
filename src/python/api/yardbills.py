import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/yardbills")
def find_yardbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("yardbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM yardbills WHERE customer = '" + customer + "'")
    return {"yardbills": cursor.fetchall()}


@app.route("/yardbills/export")
def export_yardbills():
    code = request.args.get("code")
    return {"status": os.system("yardbills-export --code " + code)}
