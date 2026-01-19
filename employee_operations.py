"""
Employee Management Operations
CRUD operations for employee data
"""

from database import db
from datetime import datetime, date


class EmployeeManager:
    """Handle all employee-related operations"""
    
    @staticmethod
    def add_employee(employee_data, user_id):
        """Add new employee to database"""
        query = """
            INSERT INTO employees (
                first_name, last_name, email, phone, date_of_birth, gender,
                address, department, position, salary, hire_date, 
                employment_status, emergency_contact, emergency_phone, created_by
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        params = (
            employee_data['first_name'],
            employee_data['last_name'],
            employee_data['email'],
            employee_data['phone'],
            employee_data['date_of_birth'],
            employee_data['gender'],
            employee_data['address'],
            employee_data['department'],
            employee_data['position'],
            employee_data['salary'],
            employee_data['hire_date'],
            employee_data['employment_status'],
            employee_data['emergency_contact'],
            employee_data['emergency_phone'],
            user_id
        )
        
        return db.execute_query(query, params)
    
    @staticmethod
    def update_employee(employee_id, employee_data):
        """Update existing employee information"""
        query = """
            UPDATE employees SET
                first_name = %s, last_name = %s, email = %s, phone = %s,
                date_of_birth = %s, gender = %s, address = %s,
                department = %s, position = %s, salary = %s,
                employment_status = %s, emergency_contact = %s, emergency_phone = %s
            WHERE employee_id = %s
        """
        
        params = (
            employee_data['first_name'],
            employee_data['last_name'],
            employee_data['email'],
            employee_data['phone'],
            employee_data['date_of_birth'],
            employee_data['gender'],
            employee_data['address'],
            employee_data['department'],
            employee_data['position'],
            employee_data['salary'],
            employee_data['employment_status'],
            employee_data['emergency_contact'],
            employee_data['emergency_phone'],
            employee_id
        )
        
        return db.execute_query(query, params)
    
    @staticmethod
    def delete_employee(employee_id):
        """Delete employee from database"""
        query = "DELETE FROM employees WHERE employee_id = %s"
        return db.execute_query(query, (employee_id,))
    
    @staticmethod
    def get_all_employees():
        """Retrieve all employees"""
        query = """
            SELECT employee_id, first_name, last_name, email, phone,
                   department, position, salary, hire_date, employment_status
            FROM employees
            ORDER BY employee_id DESC
        """
        return db.execute_query(query, fetch=True)
    
    @staticmethod
    def get_employee_by_id(employee_id):
        """Get specific employee details"""
        query = "SELECT * FROM employees WHERE employee_id = %s"
        result = db.execute_query(query, (employee_id,), fetch=True)
        return result[0] if result else None
    
    @staticmethod
    def search_employees(search_term, filter_by='all'):
        """Search employees by various criteria"""
        if filter_by == 'name':
            query = """
                SELECT employee_id, first_name, last_name, email, phone,
                       department, position, salary, hire_date, employment_status
                FROM employees
                WHERE CONCAT(first_name, ' ', last_name) LIKE %s
                ORDER BY employee_id DESC
            """
        elif filter_by == 'department':
            query = """
                SELECT employee_id, first_name, last_name, email, phone,
                       department, position, salary, hire_date, employment_status
                FROM employees
                WHERE department LIKE %s
                ORDER BY employee_id DESC
            """
        elif filter_by == 'email':
            query = """
                SELECT employee_id, first_name, last_name, email, phone,
                       department, position, salary, hire_date, employment_status
                FROM employees
                WHERE email LIKE %s
                ORDER BY employee_id DESC
            """
        else:  # all
            query = """
                SELECT employee_id, first_name, last_name, email, phone,
                       department, position, salary, hire_date, employment_status
                FROM employees
                WHERE CONCAT(first_name, ' ', last_name) LIKE %s
                   OR email LIKE %s
                   OR department LIKE %s
                   OR position LIKE %s
                ORDER BY employee_id DESC
            """
            search_pattern = f'%{search_term}%'
            return db.execute_query(query, (search_pattern, search_pattern, search_pattern, search_pattern), fetch=True)
        
        search_pattern = f'%{search_term}%'
        return db.execute_query(query, (search_pattern,), fetch=True)
    
    @staticmethod
    def get_department_statistics():
        """Get employee count by department"""
        query = """
            SELECT department, COUNT(*) as count
            FROM employees
            WHERE employment_status = 'Active'
            GROUP BY department
            ORDER BY count DESC
        """
        return db.execute_query(query, fetch=True)
    
    @staticmethod
    def get_total_employees():
        """Get total employee count"""
        query = "SELECT COUNT(*) as total FROM employees WHERE employment_status = 'Active'"
        result = db.execute_query(query, fetch=True)
        return result[0]['total'] if result else 0
    
    @staticmethod
    def get_recent_hires(limit=5):
        """Get recently hired employees"""
        query = """
            SELECT employee_id, first_name, last_name, department, position, hire_date
            FROM employees
            ORDER BY hire_date DESC
            LIMIT %s
        """
        return db.execute_query(query, (limit,), fetch=True)
    
    @staticmethod
    def update_salary(employee_id, new_salary, reason, user_id):
        """Update employee salary and log to history"""
        # Get current salary
        employee = EmployeeManager.get_employee_by_id(employee_id)
        if not employee:
            return False
        
        old_salary = employee['salary']
        
        # Update employee salary
        update_query = "UPDATE employees SET salary = %s WHERE employee_id = %s"
        if not db.execute_query(update_query, (new_salary, employee_id)):
            return False
        
        # Log to salary history
        history_query = """
            INSERT INTO salary_history (employee_id, old_salary, new_salary, effective_date, reason, updated_by)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return db.execute_query(history_query, (employee_id, old_salary, new_salary, date.today(), reason, user_id))
