from functools import wraps
from flask import session, jsonify
from models import User
from models import db


def login_required(f):
@wraps(f)
def wrapped(*args, **kwargs):
uid = session.get('user_id')
if not uid:
return jsonify({'error':'login required'}),401
user = User.query.get(uid)
if not user:
return jsonify({'error':'invalid session'}),401
return f(user, *args, **kwargs)
return wrapped