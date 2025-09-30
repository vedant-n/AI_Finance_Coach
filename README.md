## AI-Powered Life-Goal Personal Finance Coach
A lightweight personal finance coach web app that helps users connect their everyday spending habits with long-term life goals. The application is designed to be simple, free, and easy to run locally, while still providing meaningful insights into personal finance management. Users can log expenses, categorize them, and set financial goals such as saving for education, travel, or retirement. The system includes a goal-time impact calculator that dynamically shows how each expense or adjustment in spending affects the timeline for achieving specific goals.

# Features
1. Track Expenses & Goals: Log expenses with categories and notes, and create financial goals.
2. Goal-Time Impact Calculator: See how adjusting spending can change how fast you reach goals.
3. AI-driven Insights: Detect behavioral trends and emotional spending patterns.
4. Mood Tracking: Log moods to see how emotions influence spending.
5. Charts: Visualize spending trends with Chart.js.

# Tech Stack
1. Backend: Python (Flask, SQLite, SQLAlchemy)
2. Frontend: HTML, JavaScript, CSS, Chart.js
3. AI/ML: scikit-learn (simple linear regression for trends)
4. Auth: Session-based (Flask)
5. Deployment: Works locally; frontend can be hosted on GitHub Pages.

# Project Structure 
ai-life-goal-finance-coach/
├─ backend/
│ ├─ app.py # Flask app & routes
│ ├─ models.py # Database models (User, Expense, Goal, Mood)
│ ├─ ml.py # AI insights & goal impact logic
│ ├─ utils.py # Helper (login_required)
│ ├─ requirements.txt # Python dependencies
│ ├─ seed_db.py # Optional script to seed test data
├─ frontend/
│ ├─ index.html # UI
│ ├─ app.js # Frontend logic
  └─ style.css # Styling

## Setup Instructions
1. Clone the repository
   git clone https://github.com/vedant-n/ai-life-goal-finance-coach.git
   cd ai-life-goal-finance-coach
2. Backend Setup
   cd backend
   python -m venv venv
   # activate venv:
   # Mac/Linux:
   source venv/bin/activate
   # Windows (CMD):
   venv\Scripts\activate

pip install -r requirements.txt
python app.py

3. Deployment
Frontend: Upload frontend/ folder to GitHub Pages (static hosting).
Backend: Deploy backend/ on a free-tier service like Fly.io, Railway (if available), or GitHub Codespaces.
