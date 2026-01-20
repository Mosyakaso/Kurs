from flask import Flask, render_template, request, redirect, url_for, flash
from database import db, Employee, Attendance
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SECRET_KEY'] = 'secret_key'
db.init_app(app)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    # Простая проверка (в реальном проекте — база пользователей)
    if username == 'admin' and password == 'admin':
        return redirect(url_for('dashboard'))
    else:
        flash('Неверный логин или пароль')
        return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    employees = Employee.query.all()
    attendances = Attendance.query.all()
    return render_template('dashboard.html', employees=employees, attendances=attendances)

@app.route('/check_in', methods=['POST'])
def check_in():
    emp_id = request.form['employee_id']
    new_att = Attendance(employee_id=emp_id, date=datetime.now().date(), check_in=datetime.now())
    db.session.add(new_att)
    db.session.commit()
    flash('Приход отмечен')
    return redirect(url_for('dashboard'))

@app.route('/check_out', methods=['POST'])
def check_out():
    emp_id = request.form['employee_id']
    att = Attendance.query.filter_by(employee_id=emp_id, check_out=None).first()
    if att:
        att.check_out = datetime.now()
        db.session.commit()
        flash('Уход отмечен')
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)