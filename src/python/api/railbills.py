import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/railbills")
def find_railbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("railbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM railbills WHERE customer = '" + customer + "'")
    return {"railbills": cursor.fetchall()}


@app.route("/railbills/export")
def export_railbills():
    code = request.args.get("code")
    return {"status": os.system("railbills-export --code " + code)}
