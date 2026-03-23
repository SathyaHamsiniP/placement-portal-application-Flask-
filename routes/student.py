from flask import Blueprint, request, redirect, url_for, render_template, session, current_app
from models.models import db, Student, Job, Application, Company
import os
from werkzeug.utils import secure_filename

student = Blueprint('student', __name__)

def student_only():
    if not session.get("student_id"):
        return redirect(url_for("auth.login"))
    return None

@student.route("/student/dashboard")
def student_dashboard():
    check = student_only()
    if check:
        return check
    
    student_id = session.get("student_id")
    curr_student = Student.query.get(student_id)
    # Fetch applications with associated job and company data
    apps = Application.query.filter_by(student_id=student_id).all()
    
    return render_template("/student/dashboard.html", student=curr_student, applications=apps)

@student.route("/student/profile/update", methods=["POST"])
def update_profile():
    check = student_only()
    if check:
        return check
        
    student_id = session.get("student_id")
    curr_student = Student.query.get(student_id)
    
    curr_student.education = request.form.get("education")
    curr_student.skills = request.form.get("skills")
    curr_student.contact = request.form.get("contact")
    
    if 'resume' in request.files:
        file = request.files['resume']
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            filename = f"{curr_student.email.split('@')[0]}_{filename}"
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], filename))
            curr_student.resume = filename
            
    db.session.commit()
    return redirect(url_for("student.student_dashboard"))

@student.route("/student/jobs")
def browse_jobs():
    check = student_only()
    if check:
        return check
        
    query = request.args.get('q', '')
    # Only show approved and active jobs
    jobs_query = Job.query.filter_by(approved=True, status='Active')
    
    if query:
        # Search by title, company name, or skills
        jobs_query = jobs_query.join(Job.company).filter(
            (Job.title.ilike(f'%{query}%')) | 
            (Company.name.ilike(f'%{query}%')) |
            (Job.required_skills.ilike(f'%{query}%'))
        )
    
    all_jobs = jobs_query.all()
    
    # Get IDs of jobs the student has already applied to
    student_id = session.get("student_id")
    applied_job_ids = [app.job_id for app in Application.query.filter_by(student_id=student_id).all()]
    
    return render_template("/student/jobs.html", jobs=all_jobs, applied_ids=applied_job_ids, query=query)

@student.route("/student/apply/<int:job_id>")
def apply_to_job(job_id):
    check = student_only()
    if check:
        return check
        
    student_id = session.get("student_id")
    
    # Check for duplicate
    existing = Application.query.filter_by(student_id=student_id, job_id=job_id).first()
    if existing:
        return redirect(url_for("student.browse_jobs"))
        
    new_app = Application(student_id=student_id, job_id=job_id, status='Applied')
    db.session.add(new_app)
    db.session.commit()
    
    return redirect(url_for("student.student_dashboard"))