import math
import sqlite3
from datetime import date, datetime

from flask import Flask, redirect, render_template, request, url_for

from db import connect, init_db

app = Flask(__name__)
init_db()


@app.get("/")
def attendance():
    return render_template(
        "attendance.html",
        message=request.args.get("message", ""),
    )


@app.post("/attendance")
def save_attendance():
    child_name = " ".join(request.form.get("child_name", "").split())
    action = request.form.get("action")
    timestamp = datetime.now().isoformat(sep=" ", timespec="seconds")

    if not child_name:
        return render_template("attendance.html", message="Enter the child's name."), 400

    if action == "check_in":
        try:
            temperature = float(request.form.get("temperature", ""))
        except ValueError:
            return render_template("attendance.html", message="Enter a temperature in °F."), 400

        if not math.isfinite(temperature):
            return render_template("attendance.html", message="Enter a temperature in °F."), 400

        try:
            with connect() as connection:
                connection.execute(
                    """
                    INSERT INTO attendance (child_name, check_in, temperature_f)
                    VALUES (?, ?, ?)
                    """,
                    (child_name, timestamp, temperature),
                )
        except sqlite3.IntegrityError:
            return render_template("attendance.html", message="This child is already signed in."), 409

        message = f"{child_name} was signed in."

    elif action == "check_out":
        with connect() as connection:
            result = connection.execute(
                """
                UPDATE attendance
                SET check_out = ?
                WHERE child_name = ? AND check_out IS NULL
                """,
                (timestamp, child_name),
            )

        if result.rowcount == 0:
            return render_template("attendance.html", message="No open check-in found for this child."), 404

        message = f"{child_name} was signed out."

    else:
        return render_template("attendance.html", message="Choose Sign In or Sign Out."), 400

    return redirect(url_for("attendance", message=message), code=303)


@app.get("/history")
def history():
    selected_date = request.args.get("date") or date.today().isoformat()

    try:
        selected_date = date.fromisoformat(selected_date).isoformat()
    except ValueError:
        return "Enter a valid date.", 400

    with connect() as connection:
        records = connection.execute(
            """
            SELECT child_name, check_in, temperature_f, check_out
            FROM attendance
            WHERE date(check_in) = ? OR date(check_out) = ?
            ORDER BY check_in
            """,
            (selected_date, selected_date),
        ).fetchall()

    return render_template(
        "history.html",
        records=records,
        selected_date=selected_date,
    )