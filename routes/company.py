from flask import Blueprint, request, redirect, url_for, render_template, session
from models.models import *

company = Blueprint('company', __name__)

def company_only():
    if session.get("role") != "company" or "company_id" not in session:
        return redirect("/login")

@company.route("/company/dashboard")
def company_dashboard():
    check = company_only()
    if check:
        return check
    company_id = session.get("company_id")
    company_name = Company.query.get(company_id).name
    industry = Company.query.get(company_id).industry
    stats = {
        "total_jobs" : Job.query.filter_by(company_id=company_id).count(),
        "total_applications" : Application.query.join(Job).filter(Job.company_id == company_id).count(),
        "approved_jobs" : Job.query.filter_by(company_id=company_id, approved=True).count(),
        "pending_jobs" : Job.query.filter_by(company_id=company_id, approved=False).count()
    }

    jobs = Job.query.filter_by(company_id=company_id).all()
    
    return render_template("/company/dashboard.html", stats=stats, jobs=jobs, company_name=company_name, industry=industry)

@company.route('/company/job/new', methods=['GET', 'POST'])
def new_job():
    check = company_only()
    if check:
        return check
    if request.method == 'POST':
        title = request.form.get("title")
        description = request.form.get("description")
        salary = request.form.get("salary")
        location = request.form.get("location")
        company_id = session.get("company_id")
        job = Job(title=title, description=description, salary=salary, location=location, company_id=company_id)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for("company.company_dashboard"))
    return render_template("/company/new_job.html")

@company.route('/company/job/<int:id>/applications')
def job_applications(id):
    check = company_only()
    if check:
        return check
    applications = Application.query.filter_by(job_id=id).all()
    return render_template("/company/job_applications.html", applications=applications)