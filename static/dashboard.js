// Global variables
let userRole = document.body.getAttribute('data-role') || 'employee';
let refreshInterval = null;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    setupEventListeners();
    loadTodayAttendance();
    loadPayrollData();
    
    // Auto-refresh all data every 10 seconds for real-time synchronization
    refreshInterval = setInterval(() => {
        loadTodayAttendance();
        // Also refresh payroll if the section is currently active
        if (document.getElementById('payroll').classList.contains('active')) {
            loadPayrollData();
        }
    }, 10000);
});

// Setup event listeners
function setupEventListeners() {
    // Section navigation
    document.querySelectorAll('.nav-item[data-section]').forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const section = this.getAttribute('data-section');
            switchSection(section);
        });
    });
    
    // Refresh button
    const refreshBtn = document.getElementById('refreshBtn');
    if (refreshBtn) {
        refreshBtn.addEventListener('click', loadTodayAttendance);
    }
    
    // Mark attendance buttons
    const markPresentBtn = document.getElementById('markPresentBtn');
    const markAbsentBtn = document.getElementById('markAbsentBtn');
    
    if (markPresentBtn) {
        markPresentBtn.addEventListener('click', () => markAttendance('P'));
    }
    
    if (markAbsentBtn) {
        markAbsentBtn.addEventListener('click', () => markAttendance('A'));
    }
    
    // Download payroll
    const downloadBtn = document.getElementById('downloadPayrollBtn');
    if (downloadBtn) {
        downloadBtn.addEventListener('click', downloadPayrollCSV);
    }
}

// Switch between sections
function switchSection(sectionName) {
    // Hide all sections
    document.querySelectorAll('.content-section').forEach(section => {
        section.classList.remove('active');
    });
    
    // Remove active class from nav items
    document.querySelectorAll('.nav-item').forEach(item => {
        item.classList.remove('active');
    });
    
    // Show selected section
    const section = document.getElementById(sectionName);
    if (section) {
        section.classList.add('active');
    }
    
    // Mark nav item as active
    document.querySelector(`[data-section="${sectionName}"]`).classList.add('active');
    
    // Load data if switching to payroll
    if (sectionName === 'payroll') {
        loadPayrollData();
    }
}

// Load today's attendance
function loadTodayAttendance() {
    fetch('/api/attendance/today')
        .then(response => {
            if (!response.ok) throw new Error('Failed to load attendance');
            return response.json();
        })
        .then(data => {
            updateAttendanceDisplay(data);
        })
        .catch(error => {
            console.error('Error loading attendance:', error);
            showToast('Failed to load attendance data', 'error');
        });
}

// Update attendance display
function updateAttendanceDisplay(data) {
    // Update counts
    document.getElementById('presentCount').textContent = data.present_count;
    document.getElementById('absentCount').textContent = data.absent_count;
    document.getElementById('totalCount').textContent = data.present_count + data.absent_count;
    
    // Update present list
    const presentList = document.getElementById('presentList');
    if (data.present.length === 0) {
        presentList.innerHTML = '<div class="loading">No one present yet</div>';
    } else {
        presentList.innerHTML = data.present.map(emp => `
            <div class="employee-item present">
                <div>
                    <div class="employee-name">${emp.name}</div>
                    <div class="employee-id">ID: ${emp.employee_id}</div>
                </div>
                <div class="employee-status">✅ Present</div>
            </div>
        `).join('');
    }
    
    // Update absent list
    const absentList = document.getElementById('absentList');
    if (data.absent.length === 0) {
        absentList.innerHTML = '<div class="loading">No absences yet</div>';
    } else {
        absentList.innerHTML = data.absent.map(emp => `
            <div class="employee-item absent">
                <div>
                    <div class="employee-name">${emp.name}</div>
                    <div class="employee-id">ID: ${emp.employee_id}</div>
                </div>
                <div class="employee-status">❌ Absent</div>
            </div>
        `).join('');
    }
}

// Mark attendance
function markAttendance(status) {
    const employeeSelect = document.getElementById('employeeSelect');
    const myEmployeeId = document.getElementById('myEmployeeId');
    const today = new Date().toISOString().split('T')[0];
    
    let employeeId;
    
    // If it's an employee view, use their own ID
    if (myEmployeeId && myEmployeeId.value) {
        employeeId = parseInt(myEmployeeId.value);
    } else if (employeeSelect) {
        employeeId = parseInt(employeeSelect.value);
    }
    
    if (!employeeId) {
        showToast('Please select an employee', 'error');
        return;
    }
    
    const statusText = status === 'P' ? 'Present' : 'Absent';
    
    fetch('/api/attendance/mark', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            employee_id: employeeId,
            status: status,
            date: today
        })
    })
    .then(response => {
        if (!response.ok) throw new Error('Failed to mark attendance');
        return response.json();
    })
    .then(data => {
        showToast(`✅ Marked as ${statusText}`, 'success');
        loadTodayAttendance(); // Refresh the display
        loadPayrollData();     // Update payroll calculations immediately
        if (employeeSelect) {
            employeeSelect.value = ''; // Reset select
        }
    })
    .catch(error => {
        console.error('Error marking attendance:', error);
        showToast('Failed to mark attendance', 'error');
    });
}

// Load payroll data
function loadPayrollData() {
    fetch('/api/payroll/summary')
        .then(response => {
            if (!response.ok) throw new Error('Failed to load payroll');
            return response.json();
        })
        .then(data => {
            updatePayrollTable(data.payroll);
        })
        .catch(error => {
            console.error('Error loading payroll:', error);
            showToast('Failed to load payroll data', 'error');
        });
}

// Update payroll table
function updatePayrollTable(payrollData) {
    const tbody = document.getElementById('payrollBody');
    
    if (payrollData.length === 0) {
        tbody.innerHTML = '<tr><td colspan="8" class="loading">No payroll data available</td></tr>';
        return;
    }
    
    tbody.innerHTML = payrollData.map(row => `
        <tr>
            <td>${row.employee_id}</td>
            <td>${row.employee_name}</td>
            <td>${row.department}</td>
            <td>₹${formatCurrency(row.monthly_salary)}</td>
            <td>${row.present_days}</td>
            <td>${row.absent_days}</td>
            <td style="color: ${row.deduction > 0 ? '#e74c3c' : '#2ecc71'}">
                ₹${formatCurrency(row.deduction)}
            </td>
            <td style="font-weight: 600; color: #2ecc71">
                ₹${formatCurrency(row.final_salary)}
            </td>
        </tr>
    `).join('');
}

// Download payroll as CSV
function downloadPayrollCSV() {
    fetch('/api/payroll/summary')
        .then(response => {
            if (!response.ok) throw new Error('Failed to load payroll');
            return response.json();
        })
        .then(data => {
            const payroll = data.payroll;
            if (payroll.length === 0) {
                showToast('No data to download', 'error');
                return;
            }
            
            // Create CSV content
            const headers = ['Employee ID', 'Name', 'Department', 'Monthly Salary', 'Present Days', 'Absent Days', 'Deduction', 'Final Salary'];
            const rows = payroll.map(row => [
                row.employee_id,
                row.employee_name,
                row.department,
                row.monthly_salary,
                row.present_days,
                row.absent_days,
                row.deduction,
                row.final_salary
            ]);
            
            let csvContent = headers.join(',') + '\n';
            rows.forEach(row => {
                csvContent += row.join(',') + '\n';
            });
            
            // Download
            const blob = new Blob([csvContent], { type: 'text/csv' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `payroll_${new Date().toISOString().split('T')[0]}.csv`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
            
            showToast('Payroll downloaded successfully', 'success');
        })
        .catch(error => {
            console.error('Error downloading payroll:', error);
            showToast('Failed to download payroll', 'error');
        });
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast show ${type}`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Format currency
function formatCurrency(value) {
    return new Intl.NumberFormat('en-IN', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(value);
}

// Cleanup on page unload
window.addEventListener('beforeunload', () => {
    if (refreshInterval) {
        clearInterval(refreshInterval);
    }
});
