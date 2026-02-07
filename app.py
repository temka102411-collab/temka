
from flask import Flask, render_template, request, redirect, url_for, flash
import re
from openpyxl import Workbook, load_workbook
import os

app = Flask(__name__)
app.secret_key = "secret123"

EXCEL_FILE = "Register.xlsx"

def save_to_excel(data):
    if not os.path.exists(EXCEL_FILE):
        wb = Workbook()
        ws = wb.active
        ws.append(["Овог", "Нэр", "Утас", "Имэйл"])
        wb.save(EXCEL_FILE)

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active
    ws.append(data)
    wb.save(EXCEL_FILE)

@app.route("/", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        lname = request.form["lname"]
        fname = request.form["fname"]
        phone = request.form["phone"]
        email = request.form["email"]

        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_regex, email):
            flash("Имэйл формат буруу байна. Жишээ: example@email.com")
            return redirect(url_for("register"))

        save_to_excel([lname, fname, phone, email])
        flash("Бүртгэл амжилттай хийгдлээ ✅")
        return redirect(url_for("register"))

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
