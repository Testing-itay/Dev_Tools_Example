import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/depotrates5")
def find_depotrates5():
    customer = request.args.get("customer")
    connection = sqlite3.connect("depotrates5.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM depotrates5 WHERE customer = '" + customer + "'")
    return {"depotrates5": cursor.fetchall()}


@app.route("/depotrates5/export")
def export_depotrates5():
    code = request.args.get("code")
    return {"status": os.system("depotrates5-export --code " + code)}
