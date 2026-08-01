from flask import Flask, render_template, request, redirect, url_for
import os
import json
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
DATA_FILE = "reminders.json"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ----------------------------

def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return []

# ----------------------------

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ----------------------------

@app.route("/")
def home():
    return render_template("home.html")

# ----------------------------

@app.route("/reminder")
def reminder():

    reminders = load_data()

    return render_template(
        "reminder.html",
        reminders=reminders
    )

# ----------------------------

@app.route("/doctor")
def doctor():

    reminders = load_data()

    return render_template(
        "doctor.html",
        reminders=reminders
    )

# ----------------------------

@app.route("/status")
def status():

    reminders = load_data()

    return render_template(
        "status.html",
        reminders=reminders
    )

# ----------------------------

@app.route("/add", methods=["POST"])
def add():

    reminders = load_data()

    medicine = request.form["medicine"]
    time = request.form["time"]

    doctor = request.form["doctor"]
    consult_date = request.form["consult_date"]
    consult_time = request.form["consult_time"]

    file = request.files["photo"]

    filename = ""

    if file.filename != "":
        filename = secure_filename(file.filename)
        file.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )
        )

    reminders.append({

        "medicine": medicine,

        "time": time,

        "doctor": doctor,

        "consult_date": consult_date,

        "consult_time": consult_time,

        "photo": filename,

        "taken": False

    })

    save_data(reminders)

    return redirect("/reminder")

# ----------------------------

@app.route("/taken/<int:id>")
def taken(id):

    reminders = load_data()

    reminders[id]["taken"] = True

    save_data(reminders)

    return redirect("/status")

# ----------------------------

@app.route("/delete/<int:id>")
def delete(id):

    reminders = load_data()

    reminders.pop(id)

    save_data(reminders)

    return redirect("/status")

# ----------------------------

if __name__ == "__main__":
    app.run(debug=True)