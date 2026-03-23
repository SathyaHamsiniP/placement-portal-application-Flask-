from flask import Blueprint, request, redirect, session, render_template, url_for
from models.models import db, Student, Company, Job, Application

admin = Blueprint('admin', __name__)


# ---------------- ADMIN ACCESS CONTROL ---------------- #

def admin_only():
    if not session.get("admin_id"):
        return redirect(url_for("auth.login"))
    return None


# ---------------- DASHBOARD ANALYTICS ---------------- #

@admin.route("/admin/dashboard")
def admin_dashboard():

    if "admin_id" not in session:
        return redirect("/login")

    check = admin_only()
    if check:
        return check

    stats = {
        "total_students": Student.query.count(),
        "total_companies": Company.query.count(),
        "approved_companies" : Company.query.filter_by(approved=True).count(),
        "pending_companies" : Company.query.filter_by(approved=False).count(),
        "total_jobs": Job.query.count(),
        "total_applications": Application.query.count()
    }

    return render_template("admin/dashboard.html", stats=stats)


# ---------------- COMPANY APPROVAL SYSTEM ---------------- #

@admin.route('/admin/companies/pending')
def pending_companies():

    check = admin_only()
    if check:
        return check

    companies = Company.query.filter_by(approved=False).all()

    return render_template(
        "admin/pending_companies.html",
        companies=companies
    )


@admin.route('/admin/companies/accept/<int:id>')
def approve_company(id):

    check = admin_only()
    if check:
        return check

    company = Company.query.get(id)

    if company is None:
        return {"error": "Company not found"}, 404

    company.approved = True
    db.session.commit()

    return redirect(url_for("admin.pending_companies"))


@admin.route('/admin/companies/reject/<int:id>')
def reject_company(id):

    check = admin_only()
    if check:
        return check

    company = Company.query.get(id)

    if company is None:
        return {"error": "Company not found"}, 404

    db.session.delete(company)
    db.session.commit()

    return redirect(url_for("admin.pending_companies"))


# ---------------- JOB APPROVAL SYSTEM ---------------- #

@admin.route('/admin/jobs/pending')
def pending_jobs():

    check = admin_only()
    if check:
        return check

    jobs = Job.query.filter_by(approved=False).all()

    return render_template(
        "admin/pending_jobs.html",
        jobs=jobs
    )


@admin.route('/admin/jobs/accept/<int:id>')
def accept_job(id):

    check = admin_only()
    if check:
        return check

    job = Job.query.get(id)

    if job is None:
        return {"error": "Job not found"}, 404

    job.approved = True
    db.session.commit()

    return redirect(url_for("admin.pending_jobs"))


@admin.route('/admin/jobs/reject/<int:id>')
def reject_job(id):

    check = admin_only()
    if check:
        return check

    job = Job.query.get(id)

    if job is None:
        return {"error": "Job not found"}, 404

    db.session.delete(job)
    db.session.commit()

    return redirect(url_for("admin.pending_jobs"))


# ---------------- VIEW ENTITIES ---------------- #

@admin.route('/admin/students')
def students():

    check = admin_only()
    if check:
        return check

    q = request.args.get('q', '').strip()

    if q:
        filters = (
            Student.name.ilike(f'%{q}%') |
            Student.email.ilike(f'%{q}%')
        )
        if q.isdigit():
            filters = filters | (Student.id == int(q))
        data = Student.query.filter(filters).all()
    else:
        data = Student.query.all()

    return render_template(
        "admin/students.html",
        students=data,
        query=q
    )


@admin.route('/admin/companies')
def companies():

    check = admin_only()
    if check:
        return check

    q = request.args.get('q', '').strip()

    if q:
        filters = (
            Company.name.ilike(f'%{q}%') |
            Company.industry.ilike(f'%{q}%')
        )
        if q.isdigit():
            filters = filters | (Company.id == int(q))
        data = Company.query.filter(filters).all()
    else:
        data = Company.query.all()

    return render_template(
        "admin/companies.html",
        companies=data,
        query=q
    )


@admin.route('/admin/jobs')
def jobs():

    check = admin_only()
    if check:
        return check

    data = Job.query.all()

    return render_template(
        "admin/jobs.html",
        jobs=data
    )


@admin.route('/admin/applications')
def applications():

    check = admin_only()
    if check:
        return check

    data = Application.query.all()

    return render_template(
        "admin/applications.html",
        applications=data
    )


# ---------------- SEARCH SYSTEM ---------------- #

@admin.route('/admin/students/search')
def search_student():

    check = admin_only()
    if check:
        return check

    keyword = request.args.get('q')

    if not keyword:
        return render_template("admin/search_students.html", students=[])

    students = Student.query.filter(
        (Student.name.contains(keyword)) |
        (Student.contact.contains(keyword))
    ).all()

    if keyword.isdigit():
        students += Student.query.filter_by(id=int(keyword)).all()

    return render_template(
        "admin/search_students.html",
        students=students
    )


@admin.route('/admin/companies/search')
def search_company():

    check = admin_only()
    if check:
        return check

    keyword = request.args.get('q')

    if not keyword:
        return render_template("admin/search_companies.html", companies=[])

    companies = Company.query.filter(
        (Company.name.contains(keyword)) |
        (Company.industry.contains(keyword))
    ).all()

    return render_template(
        "admin/search_companies.html",
        companies=companies
    )


# ---------------- DEACTIVATE USERS ---------------- #

@admin.route("/admin/students/deactivate/<int:id>")
def deactivate_student(id):

    check = admin_only()
    if check:
        return check

    student = Student.query.get(id)

    if student is None:
        return {"error": "Student not found"}, 404

    student.active = False
    db.session.commit()

    return redirect(url_for("admin.students"))


@admin.route("/admin/companies/deactivate/<int:id>")
def deactivate_company(id):

    check = admin_only()
    if check:
        return check

    company = Company.query.get(id)

    if company is None:
        return {"error": "Company not found"}, 404

    company.active = False
    db.session.commit()

    return redirect(url_for("admin.companies"))