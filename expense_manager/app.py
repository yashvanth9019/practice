from flask import Flask, render_template, request, redirect, session, jsonify, flash
from pymongo import MongoClient
from flask_bcrypt import Bcrypt
from datetime import datetime
from bson.objectid import ObjectId

app = Flask(__name__)
app.secret_key = "expense_secret"
bcrypt = Bcrypt(app)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["expense_db"]
users = db["users"]
expenses = db["expenses"]

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = users.find_one({"email": request.form["email"]})
        if user and bcrypt.check_password_hash(user["password"], request.form["password"]):
            session["user"] = user["email"]
            return redirect("/dashboard")
        else:
            flash("Invalid email or password", "error")
    return render_template("login.html")

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        existing_user = users.find_one({"email": request.form["email"]})
        if existing_user:
            flash("Email already registered. Please login.", "error")
            return redirect("/register")
        
        users.insert_one({
            "name": request.form["name"],
            "email": request.form["email"],
            "password": bcrypt.generate_password_hash(request.form["password"]),
            "allowance": 0
        })
        flash("Registration successful! Please login.", "success")
        return redirect("/")
    return render_template("register.html")

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    user = users.find_one({"email": session["user"]})
    user_expenses = list(expenses.find({"email": session["user"]}))
    return render_template("dashboard.html", user=user, expenses=user_expenses)

# ---------------- ADD EXPENSE ----------------
@app.route("/add_expense", methods=["POST"])
def add_expense():
    expenses.insert_one({
        "email": session["user"],
        "title": request.form["title"],
        "amount": float(request.form["amount"]),
        "date": datetime.now().strftime("%Y-%m-%d")
    })
    return redirect("/dashboard")

# ---------------- DELETE EXPENSE ----------------
@app.route("/delete/<id>")
def delete(id):
    expenses.delete_one({"_id": ObjectId(id)})
    return redirect("/dashboard")

# ---------------- UPDATE ALLOWANCE ----------------
@app.route("/allowance", methods=["POST"])
def allowance():
    users.update_one(
        {"email": session["user"]},
        {"$set": {"allowance": float(request.form["allowance"])}}
    )
    return redirect("/dashboard")

# ---------------- GRAPH DATA ----------------
@app.route("/graph")
def graph():
    data = list(expenses.find({"email": session["user"]}))
    for d in data:
        d["_id"] = str(d["_id"])
    return jsonify(data)

# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
