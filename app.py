from flask import Flask, render_template, request, redirect , session
import sqlite3
from datetime import date

app = Flask(__name__)
app.secret_key = "secret123"
# Database connection
def get_db():
    return sqlite3.connect("employees.db")

# Create tables
with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS employee(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        daily_salary INTEGER
    )
    """)
    db.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        emp_id INTEGER,
        date TEXT,
        status TEXT
    )
    """)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add_employee", methods=["GET", "POST"])
def add_employee():
    if request.method == "POST":
        name = request.form["name"]
        salary = request.form["salary"]
        db = get_db()
        db.execute("INSERT INTO employee (name, daily_salary) VALUES (?,?)", (name, salary))
        db.commit()
        return redirect("/")
    return render_template("add_employee.html")

@app.route("/attendance", methods=["GET", "POST"])
def attendance():
    db = get_db()
    employees = db.execute("SELECT * FROM employee").fetchall()

    if request.method == "POST":
        emp_id = request.form["emp_id"]
        status = request.form["status"]
        today = date.today().isoformat()
        db.execute("INSERT INTO attendance (emp_id, date, status) VALUES (?,?,?)",
                   (emp_id, today, status))
        db.commit()
        return redirect("/attendance")

    return render_template("attendance.html", employees=employees)

@app.route("/salary")
def salary():
    db = get_db()
    employees = db.execute("SELECT * FROM employee").fetchall()
    result = []

    for emp in employees:
        days = db.execute("""
            SELECT COUNT(*) FROM attendance 
            WHERE emp_id=? AND status='Present'
        """, (emp[0],)).fetchone()[0]

        total_salary = days * emp[2]
        result.append((emp[1], days, total_salary))

    return render_template("salary.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
with get_db() as db:
    db.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)
with get_db() as db:
    user = db.execute("SELECT * FROM users WHERE username='admin'").fetchone()
    if not user:
        db.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            ("admin", "admin123")
        )
        db.commit()
app = Flask(__name__)
app.secret_key = "secret123"
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin":
            session["user"] = "admin"
            return redirect("/")
        else:
            return render_template("login.html", error="Invalid login")

    return render_template("login.html")
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         username = request.form["username"]
#         password = request.form["password"]

#         db = get_db()
#         user = db.execute(
#             "SELECT * FROM users WHERE username=? AND password=?",
#             (username, password)
#         ).fetchone()

#         if user:
#             session["user"] = username
#             return redirect("/")
#         else:
#             return render_template("login.html", error="Invalid credentials")

#     return render_template("login.html")
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")
@app.route("/")
def index():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html")
@app.route("/test")
def test():
    return "Flask is working"
# from flask import Flask, render_template, request, redirect, session
# import sqlite3
# from datetime import date

# # ---------------- APP SETUP ----------------
# app = Flask(__name__)
# app.secret_key = "secret123"

# # ---------------- DATABASE ----------------
# def get_db():
#     return sqlite3.connect("employees.db")

# # Create tables (runs once automatically)
# with get_db() as db:
#     db.execute("""
#     CREATE TABLE IF NOT EXISTS employee(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         daily_salary INTEGER
#     )
#     """)
#     db.execute("""
#     CREATE TABLE IF NOT EXISTS attendance(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         emp_id INTEGER,
#         date TEXT,
#         status TEXT
#     )
#     """)
#     db.execute("""
#     CREATE TABLE IF NOT EXISTS users(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT UNIQUE,
#         password TEXT
#     )
#     """)

#     # Create default admin user
#     user = db.execute("SELECT * FROM users WHERE username='admin'").fetchone()
#     if not user:
#         db.execute(
#             "INSERT INTO users (username, password) VALUES (?, ?)",
#             ("admin", "admin123")
#         )
#         db.commit()

# # ---------------- LOGIN ----------------
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     if request.method == "POST":
#         username = request.form["username"]
#         password = request.form["password"]

#         db = get_db()
#         user = db.execute(
#             "SELECT * FROM users WHERE username=? AND password=?",
#             (username, password)
#         ).fetchone()

#         if user:
#             session["user"] = username
#             return redirect("/")
#         else:
#             return render_template("login.html", error="Invalid username or password")

#     return render_template("login.html")

# # ---------------- LOGOUT ----------------
# @app.route("/logout")
# def logout():
#     session.pop("user", None)
#     return redirect("/login")

# # ---------------- HOME ----------------
# @app.route("/")
# def index():
#     if "user" not in session:
#         return redirect("/login")
#     return render_template("index.html")

# # ---------------- ADD EMPLOYEE ----------------
# @app.route("/add_employee", methods=["GET", "POST"])
# def add_employee():
#     if "user" not in session:
#         return redirect("/login")

#     if request.method == "POST":
#         name = request.form["name"]
#         salary = request.form["salary"]

#         db = get_db()
#         db.execute(
#             "INSERT INTO employee (name, daily_salary) VALUES (?, ?)",
#             (name, salary)
#         )
#         db.commit()
#         return redirect("/")

#     return render_template("add_employee.html")

# # ---------------- ATTENDANCE ----------------
# @app.route("/attendance", methods=["GET", "POST"])
# def attendance():
#     if "user" not in session:
#         return redirect("/login")

#     db = get_db()
#     employees = db.execute("SELECT * FROM employee").fetchall()

#     if request.method == "POST":
#         emp_id = request.form["emp_id"]
#         status = request.form["status"]
#         today = date.today().isoformat()

#         db.execute(
#             "INSERT INTO attendance (emp_id, date, status) VALUES (?, ?, ?)",
#             (emp_id, today, status)
#         )
#         db.commit()
#         return redirect("/attendance")

#     return render_template("attendance.html", employees=employees)

# # ---------------- SALARY ----------------
# @app.route("/salary")
# def salary():
#     if "user" not in session:
#         return redirect("/login")

#     db = get_db()
#     employees = db.execute("SELECT * FROM employee").fetchall()
#     result = []

#     for emp in employees:
#         days = db.execute(
#             "SELECT COUNT(*) FROM attendance WHERE emp_id=? AND status='Present'",
#             (emp[0],)
#         ).fetchone()[0]

#         total_salary = days * emp[2]
#         result.append((emp[1], days, total_salary))

#     return render_template("salary.html", result=result)

# # ---------------- TEST ----------------
# @app.route("/test")
# def test():
#     return "Flask is working"

# # ---------------- RUN ----------------
# if __name__ == "__main__":
#     app.run(debug=True)
