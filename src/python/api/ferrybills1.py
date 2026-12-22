import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/ferrybills1")
def find_ferrybills1():
    customer = request.args.get("customer")
    connection = sqlite3.connect("ferrybills1.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM ferrybills1 WHERE customer = '" + customer + "'")
    return {"ferrybills1": cursor.fetchall()}


@app.route("/ferrybills1/export")
def export_ferrybills1():
    code = request.args.get("code")
    return {"status": os.system("ferrybills1-export --code " + code)}
