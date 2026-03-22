from flask import Flask
from config import Config
from models.models import db, Admin
from routes.auth import auth
from routes.admin import admin
from routes.company import company
from routes.student import student

app = Flask(__name__)
app.config.from_object(Config)
app.config["SECRET_KEY"] = "placement_portal_secret"
app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(company)
app.register_blueprint(student)

db.init_app(app)

with app.app_context():
    db.create_all()

    if not Admin.query.first():
        admin=Admin(email='admin@portal.com', password='admin123')
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)