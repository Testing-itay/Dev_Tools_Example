import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/quayon1")
def find_quayon1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("quayon1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM quayon1 WHERE customer = '" + customer + "'")
    return {"quayon1": cursor.fetchall()}


@app.route("/quayon1/export")
def export_quayon1():
    code = request.args.get("code")
    return {"status": os.system("quayon1-export --code " + code)}
