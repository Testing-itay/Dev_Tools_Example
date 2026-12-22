import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/rebates")
def find_rebates():
    customer = request.args.get("customer")
    connection = sqlite3.connect("rebates.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM rebates WHERE customer = '" + customer + "'")
    return {"rebates": cursor.fetchall()}


@app.route("/rebates/export")
def export_rebates():
    code = request.args.get("code")
    return {"status": os.system("rebates-export --code " + code)}
