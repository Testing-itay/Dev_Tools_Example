import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/quayoff1")
def find_quayoff1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("quayoff1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM quayoff1 WHERE customer = '" + customer + "'")
    return {"quayoff1": cursor.fetchall()}


@app.route("/quayoff1/export")
def export_quayoff1():
    code = request.args.get("code")
    return {"status": os.system("quayoff1-export --code " + code)}
