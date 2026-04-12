from flask import Flask
from config import Config
from models.models import db, Admin
from routes.authentication import auth
from routes.admin import admin
from routes.company_portal import company
from routes.student_portal import student
from flask_migrate import Migrate

app = Flask(__name__)
app.config.from_object(Config)
app.config["SECRET_KEY"] = "sathya-key"
app.config['UPLOAD_FOLDER'] = 'static/uploads/resumes'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Day 35: Session management for concurrent logins
# Now, admin, student, comapny can be logged in at the same time, but on different tabs
# Use incognito mode 
app.config['SESSION_PERMANENT'] = True
app.config['PERMANENT_SESSION_LIFETIME'] = 86400
app.config['SESSION_REFRESH_EACH_REQUEST'] = True

import os
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# instance folder must exist for SQLite
instance_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'instance')
if not os.path.exists(instance_path):
    os.makedirs(instance_path)

app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(company)
app.register_blueprint(student)

db.init_app(app)
migrate = Migrate(app, db)

with app.app_context():
    # Admin default creation (Table must exist via migrations first)
    try:
        if not Admin.query.first():
            admin_user = Admin(email='admin@placement.com', password='admin123')
            db.session.add(admin_user)
            db.session.commit()
    except Exception:
        pass

if __name__ == "__main__":
    app.run(debug=True)