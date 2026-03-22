from flask import Blueprint, request, redirect, url_for, render_template
from models.models import *

student = Blueprint('student', __name__)

@student.route("/student/dashboard")
def student_dashboard():
    return "Student Dashboard"