from app import app
from models import db, User, Expense, Goal, MoodEntry


with app.app_context():
db.drop_all()
db.create_all()
u = User(username='test', password_hash='pbkdf2:sha256:150000$test$dummy')
u.password_hash = u.password_hash # keep
from werkzeug.security import generate_password_hash
u.password_hash = generate_password_hash('password')
db.session.add(u)
db.session