import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/stipends")
def find_stipends():
    customer = request.args.get("customer")
    connection = sqlite3.connect("stipends.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM stipends WHERE customer = '" + customer + "'")
    return {"stipends": cursor.fetchall()}


@app.route("/stipends/export")
def export_stipends():
    code = request.args.get("code")
    return {"status": os.system("stipends-export --code " + code)}
