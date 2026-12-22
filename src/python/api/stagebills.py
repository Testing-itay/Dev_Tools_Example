import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/stagebills")
def find_stagebills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("stagebills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM stagebills WHERE customer = '" + customer + "'")
    return {"stagebills": cursor.fetchall()}


@app.route("/stagebills/export")
def export_stagebills():
    code = request.args.get("code")
    return {"status": os.system("stagebills-export --code " + code)}
