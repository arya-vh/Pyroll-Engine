from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import datetime, timedelta
import pandas as pd
import os
import logging
from functools import wraps
import json

from src.loader import load_employees, load_attendance
from src.validator import validate_attendance
from src.calculator import calculate_payroll

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = "your-secret-key-change-in-production"

# In-memory attendance storage for real-time updates
attendance_data = {}
employees_data = None

# Define role-based permissions
ROLE_PERMISSIONS = {
    "admin": ["view_all", "mark_attendance", "view_reports", "manage_users"],
    "manager": ["view_team", "mark_attendance", "view_reports"],
    "employee": ["view_self", "mark_attendance"]
}

# Sample user database (in production, use a real database)
USERS = {
    "admin": {"password": "admin123", "role": "admin", "name": "Admin User"},
    "manager_alice": {"password": "manager123", "role": "manager", "name": "Alice (Manager)", "team": [101, 102, 103]},
    "employee_ravi": {"password": "emp123", "role": "employee", "name": "Ravi (Employee)", "employee_id": 101},
    "employee_anita": {"password": "emp123", "role": "employee", "name": "Anita (Employee)", "employee_id": 102}
}

def load_data():
    """Load employee and attendance data"""
    global employees_data, attendance_data
    
    try:
        employees_data = load_employees("data/employees.csv")
        raw_attendance = load_attendance("data/attendance.csv")
        validated_attendance = validate_attendance(raw_attendance, employees_data)
        
        # Initialize attendance data
        for idx, row in validated_attendance.iterrows():
            # Ensure date is stored as YYYY-MM-DD string key for consistency with UI actions
            date_str = row['date'].strftime('%Y-%m-%d') if hasattr(row['date'], 'strftime') else str(row['date']).split(' ')[0]
            attendance_data[f"{row['employee_id']}_{date_str}"] = row['status']
            
        logger.info("Data loaded successfully")
        return True
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        return False

def require_login(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def require_role(required_role):
    """Decorator to check role permissions"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'username' not in session:
                return redirect(url_for('login'))
            
            user = USERS.get(session['username'])
            if not user or user['role'] != required_role:
                return jsonify({"error": "Unauthorized"}), 403
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = USERS.get(username)
        if user and user['password'] == password:
            session['username'] = username
            session['role'] = user['role']
            session['name'] = user['name']
            logger.info(f"User {username} logged in")
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials")
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@require_login
def dashboard():
    """Main dashboard - role-based view"""
    username = session['username']
    user = USERS[username]
    role = user['role']
    
    context = {
        'username': username,
        'name': user['name'],
        'role': role,
        'today': datetime.now().strftime('%Y-%m-%d')
    }
    
    if role == 'admin':
        context['employees'] = employees_data.to_dict('records') if employees_data is not None else []
        context['view_type'] = 'admin'
        
    elif role == 'manager':
        team_ids = user.get('team', [])
        if employees_data is not None:
            team_data = employees_data[employees_data['employee_id'].isin(team_ids)]
            context['employees'] = team_data.to_dict('records')
        else:
            context['employees'] = []
        context['view_type'] = 'manager'
        
    elif role == 'employee':
        emp_id = user.get('employee_id')
        if employees_data is not None:
            emp_data = employees_data[employees_data['employee_id'] == emp_id]
            context['employees'] = emp_data.to_dict('records')
        else:
            context['employees'] = []
        context['view_type'] = 'employee'
    
    return render_template('dashboard.html', **context)

@app.route('/api/attendance/today')
@require_login
def get_today_attendance():
    """Get attendance for today"""
    today = datetime.now().strftime('%Y-%m-%d')
    username = session['username']
    user = USERS[username]
    role = user['role']
    
    present_list = []
    absent_list = []
    
    if employees_data is not None:
        if role == 'admin':
            emp_ids = employees_data['employee_id'].tolist()
        elif role == 'manager':
            emp_ids = user.get('team', [])
        elif role == 'employee':
            emp_ids = [user.get('employee_id')]
        else:
            emp_ids = []
        
        for emp_id in emp_ids:
            key = f"{emp_id}_{today}"
            status = attendance_data.get(key, "Not Marked")
            emp_name = employees_data[employees_data['employee_id'] == emp_id]['employee_name'].values
            emp_name = emp_name[0] if len(emp_name) > 0 else f"Employee {emp_id}"
            
            record = {
                'employee_id': emp_id,
                'name': emp_name,
                'status': status
            }
            
            if status == 'P':
                present_list.append(record)
            elif status == 'A':
                absent_list.append(record)
    
    return jsonify({
        'today': datetime.now().strftime('%A, %B %d, %Y'),
        'present': present_list,
        'absent': absent_list,
        'present_count': len(present_list),
        'absent_count': len(absent_list)
    })

@app.route('/api/attendance/mark', methods=['POST'])
@require_login
def mark_attendance():
    """Mark attendance for an employee"""
    data = request.json
    employee_id = data.get('employee_id')
    status = data.get('status')  # 'P' or 'A'
    date = data.get('date', datetime.now().strftime('%Y-%m-%d'))
    
    username = session['username']
    user = USERS[username]
    
    # Authorization check
    if user['role'] == 'employee' and user.get('employee_id') != employee_id:
        return jsonify({"error": "Unauthorized"}), 403
    
    if user['role'] == 'manager' and employee_id not in user.get('team', []):
        return jsonify({"error": "Employee not in your team"}), 403
    
    if status not in ['P', 'A']:
        return jsonify({"error": "Invalid status"}), 400
    
    key = f"{employee_id}_{date}"
    attendance_data[key] = status
    
    # Persist changes to CSV file for real-time data persistence
    try:
        records = []
        for k, v in attendance_data.items():
            eid, d = k.rsplit('_', 1)
            records.append({'employee_id': int(eid), 'date': d, 'status': v})
        pd.DataFrame(records).to_csv("data/attendance.csv", index=False)
    except Exception as e:
        logger.error(f"Failed to persist attendance data: {e}")

    logger.info(f"Attendance marked: {employee_id} on {date} as {status}")
    
    return jsonify({
        'success': True,
        'message': f"Attendance marked as {'Present' if status == 'P' else 'Absent'}",
        'employee_id': employee_id,
        'status': status,
        'date': date
    })

@app.route('/api/payroll/summary')
@require_login
def get_payroll_summary():
    """Get payroll summary"""
    username = session['username']
    user = USERS[username]
    role = user['role']
    
    try:
        # Create attendance DataFrame from current attendance_data
        att_records = []
        for key, status in attendance_data.items():
            emp_id, date = key.rsplit('_', 1)
            att_records.append({
                'employee_id': int(emp_id),
                'date': date,
                'status': status
            })
        
        if not att_records:
            # Return payroll with zero attendance if no data marked yet
            payroll_df = employees_data.copy() if employees_data is not None else pd.DataFrame()
            payroll_df['present_days'] = 0
            payroll_df['absent_days'] = 0
            payroll_df['deduction'] = 0.0
            payroll_df['final_salary'] = payroll_df.get('monthly_salary', 0)
            payroll_df = payroll_df[["employee_id", "employee_name", "department", "monthly_salary", "present_days", "absent_days", "deduction", "final_salary"]]
        else:
            att_df = pd.DataFrame(att_records)
            payroll_df = calculate_payroll(att_df, employees_data)
        
        if role == 'admin':
            result = payroll_df.to_dict('records')
        elif role == 'manager':
            team_ids = user.get('team', [])
            result = payroll_df[payroll_df['employee_id'].isin(team_ids)].to_dict('records')
        elif role == 'employee':
            emp_id = user.get('employee_id')
            result = payroll_df[payroll_df['employee_id'] == emp_id].to_dict('records')
        else:
            result = []
        
        return jsonify({'payroll': result})
    except Exception as e:
        logger.error(f"Error calculating payroll: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    """Redirect to dashboard or login"""
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

if __name__ == '__main__':
    load_data()
    app.run(debug=True, port=5000)
