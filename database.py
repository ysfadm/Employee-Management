"""
Database connection and management module
Handles MySQL database operations
"""

import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG
import hashlib


class Database:
    """Database connection and operations class"""
    
    def __init__(self):
        self.connection = None
        self.cursor = None
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            if self.connection.is_connected():
                self.cursor = self.connection.cursor(dictionary=True)
                return True
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            return False
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
    
    def execute_query(self, query, params=None, fetch=False):
        """Execute SQL query"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            self.cursor.execute(query, params or ())
            
            if fetch:
                return self.cursor.fetchall()
            else:
                self.connection.commit()
                return True
        except Error as e:
            print(f"Database error: {e}")
            self.connection.rollback()
            return None if fetch else False
    
    def create_database(self):
        """Create database if it doesn't exist"""
        try:
            temp_config = DB_CONFIG.copy()
            temp_config.pop('database')
            temp_conn = mysql.connector.connect(**temp_config)
            temp_cursor = temp_conn.cursor()
            
            temp_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
            print(f"Database '{DB_CONFIG['database']}' created successfully")
            
            temp_cursor.close()
            temp_conn.close()
            return True
        except Error as e:
            print(f"Error creating database: {e}")
            return False
    
    def create_tables(self):
        """Create all necessary tables"""
        if not self.connect():
            return False
        
        tables = {
            'users': """
                CREATE TABLE IF NOT EXISTS users (
                    user_id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    full_name VARCHAR(100) NOT NULL,
                    role VARCHAR(20) NOT NULL,
                    email VARCHAR(100),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_login TIMESTAMP NULL,
                    is_active BOOLEAN DEFAULT TRUE
                )
            """,
            'employees': """
                CREATE TABLE IF NOT EXISTS employees (
                    employee_id INT AUTO_INCREMENT PRIMARY KEY,
                    first_name VARCHAR(50) NOT NULL,
                    last_name VARCHAR(50) NOT NULL,
                    email VARCHAR(100) UNIQUE NOT NULL,
                    phone VARCHAR(20),
                    date_of_birth DATE,
                    gender VARCHAR(10),
                    address TEXT,
                    department VARCHAR(50),
                    position VARCHAR(50),
                    salary DECIMAL(10, 2),
                    hire_date DATE NOT NULL,
                    employment_status VARCHAR(20) DEFAULT 'Active',
                    emergency_contact VARCHAR(100),
                    emergency_phone VARCHAR(20),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    created_by INT,
                    FOREIGN KEY (created_by) REFERENCES users(user_id)
                )
            """,
            'attendance': """
                CREATE TABLE IF NOT EXISTS attendance (
                    attendance_id INT AUTO_INCREMENT PRIMARY KEY,
                    employee_id INT NOT NULL,
                    date DATE NOT NULL,
                    check_in TIME,
                    check_out TIME,
                    status VARCHAR(20),
                    notes TEXT,
                    FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
                    UNIQUE KEY unique_attendance (employee_id, date)
                )
            """,
            'leave_requests': """
                CREATE TABLE IF NOT EXISTS leave_requests (
                    leave_id INT AUTO_INCREMENT PRIMARY KEY,
                    employee_id INT NOT NULL,
                    leave_type VARCHAR(50) NOT NULL,
                    start_date DATE NOT NULL,
                    end_date DATE NOT NULL,
                    reason TEXT,
                    status VARCHAR(20) DEFAULT 'Pending',
                    approved_by INT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
                    FOREIGN KEY (approved_by) REFERENCES users(user_id)
                )
            """,
            'salary_history': """
                CREATE TABLE IF NOT EXISTS salary_history (
                    history_id INT AUTO_INCREMENT PRIMARY KEY,
                    employee_id INT NOT NULL,
                    old_salary DECIMAL(10, 2),
                    new_salary DECIMAL(10, 2) NOT NULL,
                    effective_date DATE NOT NULL,
                    reason TEXT,
                    updated_by INT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (employee_id) REFERENCES employees(employee_id) ON DELETE CASCADE,
                    FOREIGN KEY (updated_by) REFERENCES users(user_id)
                )
            """
        }
        
        for table_name, create_query in tables.items():
            if self.execute_query(create_query):
                print(f"Table '{table_name}' created successfully")
            else:
                print(f"Error creating table '{table_name}'")
                return False
        
        # Create default admin user
        self.create_default_admin()
        return True
    
    def create_default_admin(self):
        """Create default admin user if not exists"""
        password_hash = hashlib.sha256("admin123".encode()).hexdigest()
        
        query = """
            INSERT IGNORE INTO users (username, password, full_name, role, email)
            VALUES (%s, %s, %s, %s, %s)
        """
        params = ('admin', password_hash, 'System Administrator', 'admin', 'admin@company.com')
        
        if self.execute_query(query, params):
            print("Default admin user created (username: admin, password: admin123)")
    
    def verify_user(self, username, password):
        """Verify user credentials"""
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        query = """
            SELECT user_id, username, full_name, role, email 
            FROM users 
            WHERE username = %s AND password = %s AND is_active = TRUE
        """
        
        result = self.execute_query(query, (username, password_hash), fetch=True)
        
        if result:
            # Update last login
            update_query = "UPDATE users SET last_login = NOW() WHERE user_id = %s"
            self.execute_query(update_query, (result[0]['user_id'],))
            return result[0]
        return None
    
    def initialize(self):
        """Initialize database and tables"""
        if self.create_database():
            if self.connect():
                return self.create_tables()
        return False


# Singleton instance
db = Database()


if __name__ == "__main__":
    # Test database initialization
    if db.initialize():
        print("\n✓ Database initialized successfully!")
    else:
        print("\n✗ Database initialization failed!")
