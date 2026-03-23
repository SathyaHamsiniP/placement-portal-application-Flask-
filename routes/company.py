from flask import Blueprint, request, redirect, url_for, render_template, session
from models.models import db, Company, Job, Application

company = Blueprint('company', __name__)

def company_only():
    if not session.get("company_id"):
        return redirect(url_for("auth.login"))
    return None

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
        required_skills = request.form.get("required_skills")
        experience_range = request.form.get("experience_range")
        company_id = session.get("company_id")
        job = Job(title=title, description=description, salary=salary, location=location, 
                  required_skills=required_skills, experience_range=experience_range, 
                  company_id=company_id)
        db.session.add(job)
        db.session.commit()
        return redirect(url_for("company.company_dashboard"))
    return render_template("/company/new_job.html")

@company.route('/company/job/<int:id>/toggle')
def toggle_job_status(id):
    check = company_only()
    if check:
        return check
    job = Job.query.get(id)
    if job and job.company_id == session.get("company_id"):
        job.status = "Closed" if job.status == "Active" else "Active"
        db.session.commit()
    return redirect(url_for("company.company_dashboard"))

@company.route('/company/application/<int:id>/status/<string:new_status>')
def update_application_status(id, new_status):
    check = company_only()
    if check:
        return check
    app = Application.query.get(id)
    if app and app.job.company_id == session.get("company_id"):
        app.status = new_status
        db.session.commit()
        return redirect(url_for("company.job_applications", id=app.job_id))
    return redirect(url_for("company.company_dashboard"))

@company.route('/company/job/<int:id>/applications')
def job_applications(id):
    check = company_only()
    if check:
        return check
    applications = Application.query.filter_by(job_id=id).all()
    return render_template("/company/job_applications.html", applications=applications)

@company.route('/company/shortlisted')
def view_shortlisted():
    check = company_only()
    if check:
        return check
    applications = Application.query.filter_by(status='Shortlisted').all()
    return render_template("/company/shortlisted_candidates.html", applications=applications)