from flask import Blueprint, request, redirect, url_for, render_template, session
from models.models import *

auth = Blueprint('auth', __name__)

@auth.route("/")
def index():
    return render_template("index.html")

@auth.route("/student/register", methods=["GET","POST"])
def student_register():
    if request.method == 'POST':
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        contact = request.form.get("contact")

        existing = Student.query.filter_by(email=email).first()
        if existing:
            return "Email already exists"

        student = Student(name=name, email=email, password=password, contact=contact)
        db.session.add(student)
        db.session.commit()

        return redirect('/login')

    return render_template("/auth/student_register.html")


@auth.route("/company/register", methods=['GET', 'POST'])
def company_register():
    if request.method == 'POST':

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        industry = request.form.get("industry")

        existing = Company.query.filter_by(email=email).first()
        if existing:
            return "Company email already exists"

        company=Company(name=name, email=email, password=password, approved=False, industry=industry)
        db.session.add(company)
        db.session.commit()

        return redirect('/login')

    return render_template("/auth/company_register.html")

@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == 'POST':
        role = request.form.get("role")
        email = request.form.get("email")
        password = request.form.get("password")

        if role == "admin":

            admin = Admin.query.filter_by(email=email).first()

            if admin and admin.password == password:
                session["admin_id"] = admin.id
                session["role"] = "admin"
                return redirect("/admin/dashboard")
            else:
                return render_template("/auth/login.html", error="Invalid admin email or password.")

        elif role == "student":

            student = Student.query.filter_by(email=email).first()

            if student and student.password == password:
                if not student.active:
                    return render_template("/auth/login.html", error="Your account has been deactivated.")
                session["student_id"] = student.id
                session["role"] = "student"
                return redirect("/student/dashboard")
            else:
                return render_template("/auth/login.html", error="Invalid student email or password.")

        elif role == "company":

            company = Company.query.filter_by(email=email).first()

            if company and company.password == password:
                if not company.approved:
                    return render_template("/auth/login.html", error="Company not approved yet.")
                if not company.active:
                    return render_template("/auth/login.html", error="Your account has been deactivated.")
                session["company_id"] = company.id
                session["role"] = "company"
                return redirect("/company/dashboard")
            else:
                return render_template("/auth/login.html", error="Invalid company email or password.")

    return render_template("/auth/login.html")


