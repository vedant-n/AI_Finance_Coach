from flask import Flask, request, jsonify, session
note=data.get('note',''),
date=data.get('date'))
db.session.add(e); db.session.commit()
return jsonify({'expense': e.to_dict()})
else:
rows = Expense.query.filter_by(user_id=user.id).order_by(Expense.date.desc()).all()
return jsonify({'expenses':[r.to_dict() for r in rows]})


# --- Goals ---
@app.route('/api/goals', methods=['GET','POST'])
@login_required
def goals(user):
if request.method=='POST':
d = request.json
g = Goal(user_id=user.id,
name=d.get('name','Unnamed'),
target_amount=float(d.get('target_amount',0)),
saved_amount=float(d.get('saved_amount',0)),
monthly_saving=float(d.get('monthly_saving',0)))
db.session.add(g); db.session.commit()
return jsonify({'goal':g.to_dict()})
else:
rows = Goal.query.filter_by(user_id=user.id).all()
return jsonify({'goals':[r.to_dict() for r in rows]})


# --- Mood entries (for emotional spending) ---
@app.route('/api/mood', methods=['GET','POST'])
@login_required
def mood(user):
if request.method=='POST':
d=request.json
m = MoodEntry(user_id=user.id, mood=d.get('mood','neutral'), note=d.get('note',''))
db.session.add(m); db.session.commit()
return jsonify({'mood':m.to_dict()})
else:
rows = MoodEntry.query.filter_by(user_id=user.id).order_by(MoodEntry.timestamp.desc()).limit(100).all()
return jsonify({'moods':[r.to_dict() for r in rows]})


# --- Insights & Impact ---
@app.route('/api/insights', methods=['GET'])
@login_required
def insights(user):
expenses = Expense.query.filter_by(user_id=user.id).all()
moods = MoodEntry.query.filter_by(user_id=user.id).all()
insights = behavioral_insights(expenses, moods)
return jsonify(insights)


@app.route('/api/impact', methods=['POST'])
@login_required
def impact(user):
data = request.json
goal_id = data.get('goal_id')
extra_monthly = float(data.get('extra_monthly',0))
goal = Goal.query.filter_by(id=goal_id, user_id=user.id).first()
if not goal:
return jsonify({'error':'goal not found'}),404
impact = estimate_goal_impact(goal, extra_monthly)
return jsonify(impact)


if __name__=='__main__':
app.run(debug=True)