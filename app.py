from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    notes = db.Column(db.String(500), default="")
    category = db.Column(db.String(40), default="Personal")
    priority = db.Column(db.String(20), default="Normal")
    due_date = db.Column(db.Date, nullable=True)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@app.route("/")
def index():
    filter_by = request.args.get("filter", "all")
    category = request.args.get("category", "all")
    query = Task.query
    if filter_by == "active":
        query = query.filter_by(completed=False)
    elif filter_by == "completed":
        query = query.filter_by(completed=True)
    if category != "all":
        query = query.filter_by(category=category)
    tasks = query.order_by(Task.completed.asc(), Task.created_at.desc()).all()
    total = Task.query.count()
    done = Task.query.filter_by(completed=True).count()
    return render_template("index.html", tasks=tasks, filter_by=filter_by,
                           category=category, total=total, done=done)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    if title:
        due = request.form.get("due_date") or None
        task = Task(
            title=title,
            notes=request.form.get("notes", "").strip(),
            category=request.form.get("category", "Personal"),
            priority=request.form.get("priority", "Normal"),
            due_date=datetime.strptime(due, "%Y-%m-%d").date() if due else None
        )
        db.session.add(task)
        db.session.commit()
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed = not task.completed
    db.session.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):
    task = Task.query.get_or_404(task_id)
    title = request.form.get("title", "").strip()
    if title:
        task.title = title
        task.notes = request.form.get("notes", "").strip()
        task.category = request.form.get("category", "Personal")
        task.priority = request.form.get("priority", "Normal")
        due = request.form.get("due_date") or None
        task.due_date = datetime.strptime(due, "%Y-%m-%d").date() if due else None
        db.session.commit()
    return redirect(url_for("index"))

@app.route("/api/tasks")
def api_tasks():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return jsonify([{
        "id": t.id, "title": t.title, "notes": t.notes,
        "category": t.category, "priority": t.priority,
        "due_date": t.due_date.isoformat() if t.due_date else None,
        "completed": t.completed
    } for t in tasks])

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
