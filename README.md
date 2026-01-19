# Employee Management System

A professional, GUI-based Employee Management System built with Python, Tkinter, and MySQL. This system provides comprehensive employee management capabilities with a modern, user-friendly interface suitable for portfolio demonstration.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

### Core Functionality

- **User Authentication**: Secure login system with role-based access control
- **Employee Management**: Complete CRUD operations (Create, Read, Update, Delete)
- **Advanced Search**: Multi-criteria search and filtering capabilities
- **Reports & Analytics**: Department statistics and recent hires tracking
- **Salary Management**: Salary updates with historical tracking
- **Professional UI**: Modern, responsive interface with intuitive navigation

### Technical Features

- MySQL database integration with connection pooling
- Data validation and error handling
- Secure password hashing (SHA-256)
- Real-time data updates
- Responsive design with professional styling
- Comprehensive employee records management

## 📋 Requirements

### System Requirements

- Python 3.8 or higher
- MySQL Server 8.0 or higher
- Windows/Linux/macOS

tkcalendar==1.6.1

### Python Dependencies

```
mysql-connector-python>=8.2.0
Pillow>=11.0.0
tkcalendar>=1.6.1
matplotlib>=3.8.0
python-dotenv>=1.0.0
```

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ysfadm/Employee-Management.git
cd Employee-Management
```

### 2. Install MySQL Server

Download and install MySQL Server from [MySQL Official Website](https://dev.mysql.com/downloads/mysql/)

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Copy the example file and set your credentials (do not commit real secrets):

```bash
cp .env.example .env   # Windows PowerShell: copy .env.example .env
```

Edit `.env`:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=employee_management
```

### 5. Initialize Database

The application will automatically create the database and tables on first run. You can also manually initialize:

```bash
python database.py
```

## 🎮 Usage

### Starting the Application

```bash
python main.py
```

### Default Login Credentials

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change the default password after first login for security.

### Main Features Guide

#### 1. Dashboard Overview

- View total employee count
- See department statistics
- Quick access to all features
- Real-time data updates

#### 2. Adding Employees

1. Click "Add Employee" button
2. Fill in required fields:
   - First Name, Last Name
   - Email (must be unique)
   - Department, Position
   - Salary, Hire Date
3. Optional fields:
   - Phone, Date of Birth
   - Address, Gender
   - Emergency Contact Information
4. Click "Save Employee"

#### 3. Viewing Employee Details

- Double-click any employee row
- Or right-click → "View Details"
- See complete employee information

#### 4. Editing Employees

- Right-click on employee → "Edit Employee"
- Modify required information
- Click "Update Employee"

#### 5. Searching Employees

- Enter search term in search box
- Select filter criteria:
  - All Fields
  - Name
  - Department
  - Email
- Click "Search"

#### 6. Salary Management

- Right-click employee → "Update Salary"
- Enter new salary amount
- Provide reason for change
- System maintains salary history

#### 7. Deleting Employees

- Right-click employee → "Delete Employee"
- Confirm deletion
- **Warning**: This action cannot be undone

#### 8. Reports & Analytics

- Click "View Reports"
- See employee distribution by department
- View recent hires
- Export data for further analysis

## 📁 Project Structure

```
Employee-Management/
│
├── main.py                 # Application entry point
├── login.py                # Login window and authentication
├── dashboard.py            # Main dashboard GUI
├── database.py             # Database connection and operations
├── employee_operations.py  # Employee CRUD operations
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore rules
└── README.md              # Project documentation
```

## 🗄️ Database Schema

### Users Table

- `user_id` (Primary Key)
- `username` (Unique)
- `password` (Hashed)
- `full_name`
- `role`
- `email`
- `created_at`
- `last_login`
- `is_active`

### Employees Table

- `employee_id` (Primary Key)
- `first_name`, `last_name`
- `email` (Unique)
- `phone`, `date_of_birth`, `gender`
- `address`
- `department`, `position`
- `salary`
- `hire_date`
- `employment_status`
- `emergency_contact`, `emergency_phone`
- `created_at`, `updated_at`
- `created_by` (Foreign Key → Users)

### Attendance Table

- `attendance_id` (Primary Key)
- `employee_id` (Foreign Key)
- `date`, `check_in`, `check_out`
- `status`, `notes`

### Leave Requests Table

- `leave_id` (Primary Key)
- `employee_id` (Foreign Key)
- `leave_type`
- `start_date`, `end_date`
- `reason`, `status`
- `approved_by` (Foreign Key → Users)

### Salary History Table

- `history_id` (Primary Key)
- `employee_id` (Foreign Key)
- `old_salary`, `new_salary`
- `effective_date`
- `reason`
- `updated_by` (Foreign Key → Users)

## 🔐 Security Features

- Password hashing using SHA-256
- SQL injection prevention using parameterized queries
- Input validation and sanitization
- Role-based access control
- Session management
- Error handling and logging

## 🎨 UI Features

### Color Scheme

- Primary: `#2c3e50` (Dark Blue-Gray)
- Accent: `#3498db` (Bright Blue)
- Success: `#27ae60` (Green)
- Warning: `#e74c3c` (Red)
- Background: `#ecf0f1` (Light Gray)

### Design Elements

- Modern flat design
- Responsive layouts
- Professional typography (Segoe UI)
- Intuitive navigation
- Visual feedback for user actions
- Context menus for quick access

## 🛠️ Troubleshooting

### Database Connection Issues

```
Error: Access denied for user 'root'@'localhost'
Solution: Check your MySQL password in config.py
```

```
Error: Can't connect to MySQL server
Solution: Ensure MySQL service is running
Windows: services.msc → MySQL → Start
Linux: sudo systemctl start mysql
```

### Module Import Errors

```
Error: No module named 'mysql.connector'
Solution: pip install mysql-connector-python
```

### GUI Display Issues

```
Error: GUI looks distorted
Solution: Update Tkinter or check display scaling settings
```

## 📝 Future Enhancements

- [ ] Attendance tracking system
- [ ] Leave management workflow
- [ ] Payroll calculation
- [ ] Document upload functionality
- [ ] Email notifications
- [ ] Data export (CSV, PDF, Excel)
- [ ] Advanced analytics and charts
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Mobile application

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Yusuf**

- GitHub: [@ysfadm](https://github.com/ysfadm)

## 🙏 Acknowledgments

- MySQL for robust database management
- Python Tkinter for GUI framework
- Community contributors and testers

---

**Note**: This is a portfolio project demonstrating professional Python development, database integration, and GUI design skills. Suitable for small to medium-sized organizations for employee management needs.

⭐ If you find this project useful, please give it a star on GitHub!
