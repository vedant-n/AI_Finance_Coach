from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


db = SQLAlchemy()


class User(db.Model):
id = db.Column(db.Integer, primary_key=True)
username = db.Column(db.String(80), unique=True, nullable=False)
password_hash = db.Column(db.String(200), nullable=False)


class Expense(db.Model):
id = db.Column(db.Integer, primary_key=True)
user_id = db.Column(db.Integer, nullable=False)
amount = db.Column(db.Float, nullable=False)
category = db.Column(db.String(80), nullable=False)
note = db.Column(db.String(255))
date = db.Column(db.String(30), default=datetime.utcnow().isoformat())
def to_dict(self):
return {'id':self.id,'user_id':self.user_id,'amount':self.amount,'category':self.category,'note':self.note,'date':self.date}


class Goal(db.Model):
id = db.Column(db.Integer, primary_key=True)
user_id = db.Column(db.Integer, nullable=False)
name = db.Column(db.String(120), nullable=False)
target_amount = db.Column(db.Float, nullable=False)
saved_amount = db.Column(db.Float, default=0.0)
monthly_saving = db.Column(db.Float, default=0.0)
def to_dict(self):
return {'id':self.id,'user_id':self.user_id,'name':self.name,'target_amount':self.target_amount,'saved_amount':self.saved_amount,'monthly_saving':self.monthly_saving}


class MoodEntry(db.Model):
id = db.Column(db.Integer, primary_key=True)
user_id = db.Column(db.Integer, nullable=False)
mood = db.Column(db.String(40), default='neutral')
note = db.Column(db.String(255))
timestamp = db.Column(db.String(40), default=datetime.utcnow().isoformat())
def to_dict(self):
return {'id':self.id,'user_id':self.user_id,'mood':self.mood,'note':self.note,'timestamp':self.timestamp}