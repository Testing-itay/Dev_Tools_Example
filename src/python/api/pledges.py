import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/pledges")
def find_pledges():
    customer = request.args.get("customer")
    connection = sqlite3.connect("pledges.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM pledges WHERE customer = '" + customer + "'")
    return {"pledges": cursor.fetchall()}


@app.route("/pledges/export")
def export_pledges():
    code = request.args.get("code")
    return {"status": os.system("pledges-export --code " + code)}
