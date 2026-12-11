
import os

from flask import (
    Flask, render_template, request,
    redirect, url_for, session
)

from dotenv import load_dotenv
from database import get_db_connection, initialize_database


# Load environment variables
load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY")

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

if not app.secret_key or not ADMIN_USERNAME or not ADMIN_PASSWORD:
    raise RuntimeError(
        "Please configure SECRET_KEY and admin credentials in .env"
    )

initialize_database()


# Home Page
@app.route("/")
def home():

    connection = get_db_connection()

    donors = connection.execute(
        "SELECT COUNT(*) FROM donors"
    ).fetchone()[0]

    inventory = connection.execute(
        "SELECT SUM(units) FROM blood_inventory"
    ).fetchone()[0]

    requests = connection.execute(
        "SELECT COUNT(*) FROM blood_requests"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "index.html",
        donors=donors,
        inventory=inventory or 0,
        requests=requests
    )


# Donor Registration
@app.route("/register", methods=["GET", "POST"])
def register():

    message = ""

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        blood_group = request.form["blood_group"]
        phone = request.form["phone"]
        email = request.form["email"]
        city = request.form["city"]

        try:
            age = int(age)

            if age < 18 or age > 65:
                message = "Please enter an age between 18 and 65."

            else:
                connection = get_db_connection()

                connection.execute("""
                    INSERT INTO donors
                    (name, age, gender, blood_group, phone, email, city)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    name, age, gender, blood_group,
                    phone, email, city
                ))

                connection.commit()
                connection.close()

                message = (
                    "Registration successful! "
                    "Thank you for helping save lives."
                )

        except ValueError:
            message = "Please enter a valid age."

    return render_template("register.html", message=message)


# Blood Inventory Page
@app.route("/inventory")
def inventory_page():

    connection = get_db_connection()

    inventory = connection.execute(
        "SELECT * FROM blood_inventory ORDER BY blood_group"
    ).fetchall()

    total_units = connection.execute(
        "SELECT SUM(units) FROM blood_inventory"
    ).fetchone()[0]

    connection.close()

    return render_template(
        "inventory.html",
        inventory=inventory,
        total_units=total_units or 0
    )


# Blood Request Management
@app.route("/request", methods=["GET", "POST"])
def blood_request_page():

    message = ""

    if request.method == "POST":

        patient_name = request.form["patient_name"]
        blood_group = request.form["blood_group"]
        hospital = request.form["hospital"]
        contact = request.form["contact"]

        try:
            units = int(request.form["units"])

            valid_groups = [
                "A+", "A-", "B+", "B-",
                "AB+", "AB-", "O+", "O-"
            ]

            if blood_group not in valid_groups:
                message = "Please select a valid blood group."

            elif units < 1 or units > 100:
                message = "Please enter between 1 and 100 units."

            else:
                connection = get_db_connection()

                connection.execute("""
                    INSERT INTO blood_requests
                    (patient_name, blood_group, units, hospital, contact)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    patient_name,
                    blood_group,
                    units,
                    hospital,
                    contact
                ))

                connection.commit()
                connection.close()

                message = "Blood request submitted successfully!"

        except ValueError:
            message = "Please enter a valid number of units."

    return render_template(
        "request.html",
        message=message
    )


# Test Route
@app.route("/test")
def test():

    return "Blood Bank Management System is running successfully!"


# Admin Login
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    message = ""

    if request.method == "POST":

        username = request.form.get("username", "")
        password = request.form.get("password", "")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:

            session.clear()
            session["admin_logged_in"] = True

            return redirect(url_for("admin_dashboard"))

        else:
            message = "Invalid username or password. Please try again."

    return render_template(
        "admin_login.html",
        message=message
    )


# Admin Dashboard
@app.route("/admin")
def admin_dashboard():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    connection = get_db_connection()

    donors = connection.execute(
        "SELECT COUNT(*) FROM donors"
    ).fetchone()[0]

    inventory = connection.execute(
        "SELECT SUM(units) FROM blood_inventory"
    ).fetchone()[0]

    requests = connection.execute(
        "SELECT COUNT(*) FROM blood_requests"
    ).fetchone()[0]

    stock = connection.execute(
        "SELECT * FROM blood_inventory ORDER BY blood_group"
    ).fetchall()

    # Search Donors by Blood Group
    search_group = request.args.get("blood_group", "")

    if search_group:
        donor_list = connection.execute(
            "SELECT * FROM donors WHERE blood_group = ?",
            (search_group,)
        ).fetchall()
    else:
        donor_list = connection.execute(
            "SELECT * FROM donors"
        ).fetchall()

    request_list = connection.execute(
        "SELECT * FROM blood_requests ORDER BY rowid DESC"
    ).fetchall()

    connection.close()

    return render_template(
        "admin.html",
        donors=donors,
        inventory=inventory or 0,
        requests=requests,
        stock=stock,
        donor_list=donor_list,
        request_list=request_list
    )


# Admin Logout
@app.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("admin_login"))


# Update Blood Inventory
@app.route("/admin/update-inventory", methods=["POST"])
def update_inventory():

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    blood_group = request.form.get("blood_group", "")

    try:
        units = int(request.form.get("units", ""))

        if units < 0 or units > 10000:
            return "Please enter units between 0 and 10000.", 400

        valid_groups = [
            "A+", "A-", "B+", "B-",
            "AB+", "AB-", "O+", "O-"
        ]

        if blood_group not in valid_groups:
            return "Invalid blood group.", 400

        connection = get_db_connection()

        connection.execute(
            """
            UPDATE blood_inventory
            SET units = ?
            WHERE blood_group = ?
            """,
            (units, blood_group)
        )

        connection.commit()
        connection.close()

        return redirect(url_for("admin_dashboard"))

    except ValueError:
        return "Please enter a valid number of units.", 400


# Update Blood Request Status
@app.route("/admin/update-request/<int:request_id>", methods=["POST"])
def update_request_status(request_id):

    if not session.get("admin_logged_in"):
        return redirect(url_for("admin_login"))

    status = request.form.get("status", "")

    if status not in ["Pending", "Approved", "Rejected"]:
        return "Invalid request status.", 400

    connection = get_db_connection()

    connection.execute(
        """
        UPDATE blood_requests
        SET status = ?
        WHERE id = ?
        """,
        (status, request_id)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("admin_dashboard"))


# Run Flask Application
if __name__ == "__main__":
    app.run(debug=True)

