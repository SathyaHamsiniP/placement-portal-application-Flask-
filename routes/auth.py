from flask import Blueprint, request, redirect, url_for, render_template, session, current_app
from models.models import db, Student, Company, Admin
import os
from werkzeug.utils import secure_filename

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
        education = request.form.get("education")
        skills = request.form.get("skills")

        existing = Student.query.filter_by(email=email).first()
        if existing:
            return "Email already exists"

        # Handle file upload
        resume_filename = None
        if 'resume' in request.files:
            file = request.files['resume']
            if file and file.filename != '':
                filename = secure_filename(file.filename)
                # Append email prefix to make filename unique
                filename = f"{email.split('@')[0]}_{filename}"
                file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
                resume_filename = filename

        student = Student(name=name, email=email, password=password, 
                         contact=contact, education=education, 
                         skills=skills, resume=resume_filename)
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
                session.permanent = True
                session["admin_id"] = admin.id
                return redirect("/admin/dashboard")
            else:
                return render_template("/auth/login.html", error="Invalid admin email or password.")

        elif role == "student":
            student = Student.query.filter_by(email=email).first()
            if student and student.password == password:
                if not student.active:
                    return render_template("/auth/login.html", error="Your account has been deactivated.")
                session.permanent = True
                session["student_id"] = student.id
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
                
                session.permanent = True
                session["company_id"] = company.id
                return redirect("/company/dashboard")
            else:
                return render_template("/auth/login.html", error="Invalid company email or password.")

    return render_template("/auth/login.html")

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))


