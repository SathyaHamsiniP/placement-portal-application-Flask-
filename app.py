from flask import Flask
from config import Config
from models.models import db, Admin
from routes.auth import auth

app = Flask(__name__)
app.config.from_object(Config)
app.register_blueprint(auth)

db.init_app(app)

with app.app_context():
    db.create_all()

    if not Admin.query.first():
        admin=Admin(username='admin', password='admin123')
        db.session.add(admin)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)