import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/lockbills")
def find_lockbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("lockbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM lockbills WHERE customer = '" + customer + "'")
    return {"lockbills": cursor.fetchall()}


@app.route("/lockbills/export")
def export_lockbills():
    code = request.args.get("code")
    return {"status": os.system("lockbills-export --code " + code)}
