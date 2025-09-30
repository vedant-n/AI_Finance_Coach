from sklearn.linear_model import LinearRegression
import numpy as np


def estimate_goal_impact(goal, extra_monthly):
# Basic timeline estimate in months
remaining = max(0.0, goal.target_amount - goal.saved_amount)
base_months = remaining / max(0.0001, goal.monthly_saving) if goal.monthly_saving>0 else float('inf')
# extra_monthly is additional money freed up by cutting expenses
new_monthly = goal.monthly_saving + extra_monthly
new_months = remaining / max(0.0001, new_monthly) if new_monthly>0 else float('inf')
return {'remaining':remaining, 'current_months': round(base_months,1) if base_months!=float('inf') else None, 'after_cut_months': round(new_months,1) if new_months!=float('inf') else None}




def behavioral_insights(expenses, moods):
# Very simple heuristics-based insights plus a tiny regression for monthly spend trend
if not expenses:
return {'msg':'no expenses yet','top_categories':[], 'emotional_spend':None}
# category totals
cat_totals = {}
for e in expenses:
cat_totals[e.category] = cat_totals.get(e.category,0)+e.amount
top = sorted(cat_totals.items(), key=lambda x:-x[1])[:5]


# emotional spending detection: if many expenses near mood entries of 'sad' or 'stressed', flag
mood_by_user = [m.mood.lower() for m in moods]
emotional_spend = None
if any(m in ('sad','stressed','angry','anxious') for m in mood_by_user):
emotional_spend = 'possible' # simple signal


# simple monthly trend: assume date strings contain year-month and aggregate
monthly = {}
for e in expenses:
key = e.date[:7] if e.date else 'unknown'
monthly[key] = monthly.get(key,0)+e.amount
# build regression of month index -> total
months = sorted(monthly.keys())
X = np.arange(len(months)).reshape(-1,1)
y = np.array([monthly[m] for m in months])
trend = None
try:
if len(X)>1:
m = LinearRegression().fit(X,y)
trend = float(m.coef_[0])
except Exception:
trend=None


return {'top_categories':[{'category':k,'total':v} for k,v in top], 'emotional_spend':emotional_spend, 'monthly_trend':trend}