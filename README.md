# 🚀 Role-Based Payroll Dashboard with Real-Time Attendance

A professional payroll management system featuring role-based access control and real-time attendance tracking.

## ✨ Features

### 1. **Role-Based Dashboard**
- **Admin View**: See all employees' attendance and payroll
- **Manager View**: View only their team's data
- **Employee View**: Personal attendance and salary information

### 2. **Real-Time Attendance System**
- Mark attendance as Present/Absent
- Instant dashboard updates
- Daily attendance summary with statistics
- Visual present/absent employee lists

### 3. **Payroll Management**
- Automatic salary calculations
- Deduction based on absences (₹/day)
- Downloadable CSV reports
- Real-time payroll summaries

## 🎯 System Design Features
- Modern, responsive UI
- Session-based authentication
- Role-based access control (RBAC)
- Real-time data synchronization
- Professional dashboard layouts

## 🔐 Demo Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Manager | manager_alice | manager123 |
| Employee | employee_bob | emp123 |
| Employee | employee_charlie | emp123 |

## 📋 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- Pandas

### Installation

```bash
# Install dependencies
pip install flask pandas

# Or use requirements.txt
pip install -r requirements.txt
```

### Running the Application

```bash
# Navigate to project directory
cd user-story14

# Run the Flask app
python app.py
```

Then open your browser and navigate to: **http://localhost:5000**

## 🏗️ Project Structure

```
user-story14/
├── app.py                 # Main Flask application
├── src/
│   ├── loader.py         # Data loading utilities
│   ├── validator.py      # Data validation
│   ├── calculator.py     # Payroll calculations
│   └── reporter.py       # Report generation
├── templates/
│   ├── login.html        # Login page
│   └── dashboard.html    # Dashboard UI
├── static/
│   ├── style.css         # Common styles
│   ├── dashboard.css     # Dashboard styles
│   └── dashboard.js      # Interactive functionality
├── data/
│   ├── employees.csv     # Employee master data
│   └── attendance.csv    # Attendance records
└── tests/
    └── test_payroll.py   # Test suite
```

## 💡 Key Features Explained

### Admin Dashboard
- View all employees across organization
- Mark attendance for any employee
- Full access to all reports
- System-wide statistics

### Manager Dashboard
- View only assigned team members
- Mark attendance for team
- Team-specific payroll reports
- Team statistics

### Employee Dashboard
- View personal information
- Mark own attendance
- View personal salary details
- Download personal reports

## 📊 Attendance Marking

1. Click **"Mark Attendance"** button
2. Select employee (or mark your own if employee)
3. Click **"✅ Mark Present"** or **"❌ Mark Absent"**
4. Dashboard updates instantly
5. Statistics refresh in real-time

## 💰 Payroll Calculation

- Based on present days each month
- Automatic deduction: (Monthly Salary / 30) × Absent Days
- Final Salary = Monthly Salary - Deduction

Example:
- Monthly Salary: ₹30,000
- Working days: 20
- Absent days: 2
- Daily rate: ₹1,000
- Deduction: ₹2,000
- Final Salary: ₹28,000

## 📥 Export Reports

Click **"📥 Download CSV"** to export payroll data as CSV file with:
- Employee details
- Attendance summary
- Salary calculations
- Deductions

## 🔒 Security Features

- Session-based authentication
- Role-based access control
- Protected API endpoints
- Input validation
- Error handling

## 🎨 UI/UX Highlights

- Clean, modern interface
- Color-coded status indicators
- Real-time updates
- Responsive design
- Intuitive navigation
- Toast notifications
- Statistics dashboard

## 🧪 Running Tests

```bash
pytest tests/test_payroll.py -v
```

## 📝 Notes

- All times are in 24-hour format
- Currency is in INR (₹)
- Dates follow YYYY-MM-DD format
- Real-time updates every 10 seconds

## 🚀 Future Enhancements

- Database integration (SQLite/PostgreSQL)
- Email notifications
- Mobile app
- Advanced analytics
- Leave management
- Multi-company support
- API rate limiting

## 📞 Support

For issues or questions, please check:
1. Ensure all dependencies are installed
2. Verify data files exist in `/data` directory
3. Check logs for error messages
4. Verify Flask is running on port 5000

---

**Built with ❤️ for efficient payroll management**
