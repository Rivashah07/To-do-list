import os
from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from config import config

db = SQLAlchemy()

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    db.init_app(app)
    
    return app

app = create_app(os.getenv('FLASK_CONFIG') or 'default')

# Initialize timezone from config
LOCAL_TZ = ZoneInfo(app.config['TIMEZONE'])

# ---------- Model ----------
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_at = db.Column(db.DateTime, nullable=True)
    overdue = db.Column(db.Boolean, default=False)
    priority = db.Column(db.String(20), default='medium')
    category = db.Column(db.String(50), nullable=True)

def init_db():
    with app.app_context():
        db.create_all()

init_db()

# ---------- Routes ----------
@app.route('/')
def index():
    now_utc = datetime.utcnow()
    search = request.args.get('search', '').strip()
    filter_priority = request.args.get('filter_priority', '')
    filter_category = request.args.get('filter_category', '')
    
    query = Task.query
    
    if search:
        query = query.filter(Task.content.ilike(f'%{search}%'))
    if filter_priority:
        query = query.filter(Task.priority == filter_priority)
    if filter_category:
        query = query.filter(Task.category == filter_category)
    
    tasks_raw = query.all()

    # ✅ Update overdue field in DB
    for task in tasks_raw:
        if task.due_at and not task.completed and task.due_at < now_utc:
            task.overdue = True
        else:
            task.overdue = False
    db.session.commit()

    tasks = []
    for t in tasks_raw:
        created_local = t.created_at.replace(tzinfo=ZoneInfo("UTC")).astimezone(LOCAL_TZ)
        created_str = created_local.strftime("%d-%m-%Y %I:%M %p")

        if t.due_at:
            due_local = t.due_at.replace(tzinfo=ZoneInfo("UTC")).astimezone(LOCAL_TZ)
            due_str = due_local.strftime("%d-%m-%Y %I:%M %p")
        else:
            due_str = None

        tasks.append({
            "id": t.id,
            "content": t.content,
            "completed": t.completed,
            "created_str": created_str,
            "due_str": due_str,
            "overdue": t.overdue,
            "priority": t.priority,
            "category": t.category
        })

    # Sort tasks by priority (high -> medium -> low) and overdue status
    priority_order = {'high': 0, 'medium': 1, 'low': 2}
    
    def sort_key(task):
        return (
            not task['overdue'],  # Overdue tasks first
            priority_order.get(task.get('priority', 'medium')),  # Then by priority
            task['created_str']  # Finally by creation date
        )
    
    tasks_sorted = sorted(tasks, key=sort_key)
    
    # Separate tasks into overdue and normal
    overdue_tasks = [t for t in tasks_sorted if t['overdue'] and not t['completed']]
    normal_tasks = [t for t in tasks_sorted if not t['overdue'] or t['completed']]
    
    return render_template('index.html',
                           overdue_tasks=overdue_tasks,
                           normal_tasks=normal_tasks,
                           search=search,
                           filter_priority=filter_priority,
                           filter_category=filter_category)

@app.route('/add', methods=['POST'])
def add_task():
    content = request.form.get('content', '').strip()
    due_at_str = request.form.get('due_at', '').strip()
    priority = request.form.get('priority', 'medium')
    category = request.form.get('category', '').strip() or None
    
    if not content:
        flash('Task content cannot be empty!', 'error')
        return redirect(url_for('index'))

    if category and category not in app.config['TASK_CATEGORIES']:
        flash(f'Invalid category! Please choose from: {", ".join(app.config["TASK_CATEGORIES"])}', 'error')
        return redirect(url_for('index'))

    if priority not in app.config['TASK_PRIORITIES']:
        flash(f'Invalid priority! Please choose from: {", ".join(app.config["TASK_PRIORITIES"])}', 'error')
        return redirect(url_for('index'))

    due_utc = None
    if due_at_str:
        try:
            due_local = datetime.strptime(due_at_str, '%Y-%m-%dT%H:%M')
            due_utc = due_local.replace(tzinfo=LOCAL_TZ).astimezone(ZoneInfo("UTC")).replace(tzinfo=None)
            
            # Check if due date is in the past
            if due_utc < datetime.utcnow():
                flash('Due date cannot be in the past!', 'error')
                return redirect(url_for('index'))
        except Exception:
            flash('Invalid date format!', 'error')
            return redirect(url_for('index'))

    new_task = Task(content=content, due_at=due_utc, priority=priority, category=category)
    db.session.add(new_task)
    db.session.commit()
    flash('Task added successfully!', 'success')

    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed = not task.completed
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

def main():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5001)))

if __name__ == '__main__':
    main()
