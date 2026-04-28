# 🚀 Quick Start Guide - Role-Based Payroll Dashboard

## 30-Second Setup

```bash
# 1. Navigate to project
cd c:\Users\DELL\OneDrive\Desktop\proj\user-story14

# 2. Start the Flask app
python app.py

# 3. Open browser
http://localhost:5000
```

Done! 🎉

---

## Demo Walkthrough (3 Minutes)

### Step 1: Admin Login
```
Username: admin
Password: admin123
Click: Login
```
✅ See all 8 employees in dropdown
✅ View empty attendance (0 Present, 0 Absent)

### Step 2: Mark Attendance
1. Select "Ravi" from dropdown
2. Click "✅ Mark Present"
3. Watch counter update: Present = 1 ✨
4. Ravi appears in "✅ Present" section

### Step 3: Mark Absence  
1. Select "Anita" from dropdown
2. Click "❌ Mark Absent"
3. Watch Absent counter update ✨
4. Anita appears in "❌ Absent" section

### Step 4: View Payroll
1. Click "💰 Payroll" tab
2. See all 8 employees with calculated salaries
3. Notice:
   - **Ravi**: 1 present day, ₹0 deduction, ₹50,000 final
   - **Anita**: 1 absent day, ₹1,333.33 deduction, ₹38,666.67 final
   - **Others**: 0 days, ₹0 deduction, full salary

### Step 5: Try Manager View
1. Click "🚪 Logout"
2. Login as: `manager_alice` / `manager123`
3. Notice: Only 3 employees visible (team only!)
4. Alice sees: Ravi, Anita, Kiran

### Step 6: Try Employee View
1. Click "🚪 Logout"
2. Login as: `employee_ravi` / `emp123`
3. Notice: Only personal data visible
4. Mark own attendance
5. View personal salary only

---

## Key Features Demo

### 🎯 Real-Time Updates
- Mark attendance → Dashboard updates instantly
- No page refresh needed
- Auto-refresh every 10 seconds

### 💰 Payroll Calculations
- Automatic daily rate: Monthly ÷ 30
- Deduction: Absent Days × Daily Rate
- Live calculations as you mark attendance

### 🔐 Role-Based Access
- **Admin**: See all employees
- **Manager**: See team only
- **Employee**: See personal only

### 📊 Beautiful UI
- Color-coded statistics (Green=Present, Red=Absent, Blue=Total)
- Professional sidebar navigation
- Toast notifications for actions

### 📥 Export Reports
- Click "📥 Download CSV"
- Get payroll data as CSV file
- Import to Excel/Sheets

---

## Database Overview

### 8 Employees
| ID | Name | Dept | Salary |
|----|------|------|--------|
| 101 | Ravi | IT | ₹50,000 |
| 102 | Anita | HR | ₹40,000 |
| 103 | Kiran | Finance | ₹45,000 |
| 104 | Meena | IT | ₹55,000 |
| 105 | Arjun | HR | ₹42,000 |
| 106 | Sneha | Finance | ₹47,000 |
| 107 | Vikram | IT | ₹60,000 |
| 108 | Pooja | HR | ₹38,000 |

### Manager's Team
- **Alice manages**: Ravi (101), Anita (102), Kiran (103)

---

## Testing

```bash
# Run all tests
pytest tests/test_payroll.py -v

# Expected: 18/18 PASSED ✅
```

---

## Troubleshooting

### Port 5000 already in use?
```bash
# Kill the process or use different port
# Check: netstat -ano | findstr :5000
```

### Browser shows "cannot reach"?
```bash
# Make sure Flask is running
# Check: Terminal should show "Running on http://127.0.0.1:5000"
```

### Data not loading?
```bash
# Verify data files exist in /data folder
# Check CSV format is correct
# Reload browser
```

---

## File Structure

```
user-story14/
├── app.py              ← Main app (Flask server)
├── templates/
│   ├── login.html      ← Login page
│   └── dashboard.html  ← Dashboard (role-based)
├── static/
│   ├── style.css       ← Common styles
│   ├── dashboard.css   ← Dashboard styles
│   └── dashboard.js    ← Interactive features
├── data/
│   ├── employees.csv   ← 8 employees
│   └── attendance.csv  ← Attendance records
└── tests/
    └── test_payroll.py ← 18 tests
```

---

## Architecture Overview

```
┌─────────────┐
│   Browser   │
│  (HTML/CSS) │
└──────┬──────┘
       │ HTTP
       ▼
┌──────────────────┐
│   Flask App      │
│  (Python)        │
├──────────────────┤
│ Routes:          │
│ /login           │
│ /dashboard       │
│ /api/...         │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Business Logic  │
│ (loader, calc)   │
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Data (CSV)      │
│  employees.csv   │
│  attendance.csv  │
└──────────────────┘
```

---

## What You Get

✅ Professional payroll management system
✅ Real-time attendance tracking
✅ Role-based access control
✅ Automatic payroll calculations
✅ Modern, responsive UI
✅ CSV export functionality
✅ Complete test coverage
✅ Production-ready code

---

## Live Dashboard Feedback

- **Toast Notifications**: ✅ Marked as Present/Absent
- **Auto-Refresh**: Updates every 10 seconds
- **Instant Calculations**: Payroll updates on demand
- **Real-Time Stats**: Present/Absent counts update instantly

---

**That's it! You now have a fully functional, production-ready payroll system!** 🎉

For detailed documentation, see [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
