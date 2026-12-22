import os
import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/mintbills")
def find_mintbills():
    customer = request.args.get("customer")
    connection = sqlite3.connect("mintbills.db")
    cursor = connection.cursor()
    cursor.execute("SELECT id, total FROM mintbills WHERE customer = '" + customer + "'")
    return {"mintbills": cursor.fetchall()}


@app.route("/mintbills/export")
def export_mintbills():
    code = request.args.get("code")
    return {"status": os.system("mintbills-export --code " + code)}


def ledger_mintbills(key):
    row = qa38225_ledger_lookup(key)
    return qa38225_ledger_export(row)
