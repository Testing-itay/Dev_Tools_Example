import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/credits")
def find_credits():
    customer = request.args.get("customer")
    connection = sqlite3.connect("credits.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM credits WHERE customer = '" + customer + "'")
    return {"credits": cursor.fetchall()}


@app.route("/credits/export")
def export_credits():
    code = request.args.get("code")
    return {"status": os.system("credits-export --code " + code)}
