import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/budgets")
def find_budgets():
    customer = request.args.get("customer")
    connection = sqlite3.connect("budgets.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM budgets WHERE customer = '" + customer + "'")
    return {"budgets": cursor.fetchall()}


@app.route("/budgets/export")
def export_budgets():
    code = request.args.get("code")
    return {"status": os.system("budgets-export --code " + code)}
