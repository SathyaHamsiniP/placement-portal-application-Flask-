from flask import Blueprint, request, redirect, url_for
from models.models import *

auth = Blueprint('auth', __name__)

@auth.route("/student/register", methods=["POST"])
def student_register():
    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")

    existing = Student.query.filter_by(email=email).first()
    if existing:
        return "Email already exists"

    student = Student(name=name, email=email, password=password)
    db.session.add(student)
    db.session.commit()

    return "Student Registered"


@auth.route("/company/register", methods=['POST'])
def company_register():
    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")

    existing = Company.query.filter_by(email=email).first()
    if existing:
        return "Company email already exists"

    company=Company(name=name, email=email, password=password, approved=False)
    db.session.add(company)
    db.session.commit()

    return "Company Registered"

@auth.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    admin = Admin.query.filter_by(username=email, password=password).first()
    if admin:
        return redirect("/admin/dashboard")

    company = Company.query.filter_by(email=email, password=password).first()
    if company:
        if not company.approved:
            return "Waiting for admin approval"
        return redirect("/company/dashboard")

    student = Student.query.filter_by(email=email, password=password).first()
    if student:
        return redirect("/student/dashboard")

    return "Invalid credentials"

@auth.route("/admin/dashboard")
def admin_dashboard():
    return "Admin Dashboard"

@auth.route("/student/dashboard")
def student_dashboard():
    return "Student Dashboard"

@auth.route("/company/dashboard")
def company_dashboard():
    return "Company Dashboard"