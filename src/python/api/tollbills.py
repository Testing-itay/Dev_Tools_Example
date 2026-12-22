import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/tollbills")
def find_tollbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("tollbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM tollbills WHERE customer = '" + customer + "'")
    return {"tollbills": cursor.fetchall()}


@app.route("/tollbills/export")
def export_tollbills():
    code = request.args.get("code")
    return {"status": os.system("tollbills-export --code " + code)}
