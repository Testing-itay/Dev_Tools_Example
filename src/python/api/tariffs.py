import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/tariffs")
def find_tariffs():
    customer = request.args.get("customer")
    connection = sqlite3.connect("tariffs.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM tariffs WHERE customer = '" + customer + "'")
    return {"tariffs": cursor.fetchall()}


@app.route("/tariffs/export")
def export_tariffs():
    code = request.args.get("code")
    return {"status": os.system("tariffs-export --code " + code)}
