from flask import Blueprint, render_template, request, redirect, url_for
from datetime import datetime
from .models import ToDo
from . import db

main = Blueprint('main', __name__)

@main.route('/')
def index():
    todos = ToDo.query.order_by(ToDo.created_at.desc()).all()
    return render_template('index.html', todos=todos)

@main.route('/add', methods=['POST'])
def add():
    task_text = request.form.get('task')
    if task_text:
        new_task = ToDo(task=task_text)
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for('main.index'))

@main.route('/complete/<int:task_id>')
def complete(task_id):
    task = ToDo.query.get_or_404(task_id)
    task.done = True
    task.completed_at = datetime.utcnow()
    db.session.commit()
    return redirect(url_for('main.index'))

@main.route('/delete/<int:task_id>')
def delete(task_id):
    task = ToDo.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('main.index'))
