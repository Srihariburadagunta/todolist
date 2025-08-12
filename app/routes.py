from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from . import db
from .models import ToDo, User

main = Blueprint('main', __name__)

@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return redirect(url_for('main.register'))
        new_user = User(username=username, password=generate_password_hash(password))
        db.session.add(new_user)
        db.session.commit()
        flash('Registration successful! Please log in.')
        return redirect(url_for('main.login'))
    return render_template('register.html')

@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('main.index'))
        flash('Invalid username or password')
    return render_template('login.html')

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

@main.route('/')
@login_required
def index():
    todos = ToDo.query.filter_by(user_id=current_user.id).order_by(ToDo.created_at.desc()).all()
    return render_template('index.html', todos=todos)

@main.route('/add', methods=['POST'])
@login_required
def add():
    task_text = request.form.get('task')
    category = request.form.get('category') or "General"
    deadline = request.form.get('deadline')
    deadline_dt = datetime.fromisoformat(deadline) if deadline else None
    if task_text:
        new_task = ToDo(task=task_text, category=category, deadline=deadline_dt, user_id=current_user.id)
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for('main.index'))

@main.route('/edit/<int:task_id>', methods=['GET', 'POST'])
@login_required
def edit(task_id):
    todo = ToDo.query.get_or_404(task_id)
    if todo.user_id != current_user.id:
        return redirect(url_for('main.index'))
    if request.method == 'POST':
        todo.task = request.form['task']
        todo.category = request.form.get('category')
        deadline = request.form.get('deadline')
        todo.deadline = datetime.fromisoformat(deadline) if deadline else None
        db.session.commit()
        return redirect(url_for('main.index'))
    return render_template('edit.html', todo=todo)

@main.route('/complete/<int:task_id>')
@login_required
def complete(task_id):
    task = ToDo.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        return redirect(url_for('main.index'))
    task.done = True
    task.completed_at = datetime.utcnow()
    db.session.commit()
    return redirect(url_for('main.index'))

@main.route('/delete/<int:task_id>')
@login_required
def delete(task_id):
    task = ToDo.query.get_or_404(task_id)
    if task.user_id != current_user.id:
        return redirect(url_for('main.index'))
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('main.index'))
