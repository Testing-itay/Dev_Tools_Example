import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates18")
def find_depotrates18():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates18.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates18 WHERE customer = '" + customer + "'")
    return {"depotrates18": cursor.fetchall()}


@app.route("/depotrates18/export")
def export_depotrates18():
    code = request.args.get("code")
    return {"status": os.system("depotrates18-export --code " + code)}
