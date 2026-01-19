"""
Setup and Database Initialization Script
Run this script to set up the database and verify installation
"""

import sys
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def check_mysql_connection():
    """Check if MySQL server is accessible"""
    print("Checking MySQL connection...")
    try:
        temp_config = DB_CONFIG.copy()
        temp_config.pop('database', None)
        connection = mysql.connector.connect(**temp_config)
        
        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"✓ Successfully connected to MySQL Server version {db_info}")
            connection.close()
            return True
    except Error as e:
        print(f"✗ Error connecting to MySQL: {e}")
        print("\nTroubleshooting tips:")
        print("1. Make sure MySQL Server is running")
        print("2. Check your credentials in config.py")
        print("3. Verify MySQL service status:")
        print("   - Windows: services.msc → MySQL")
        print("   - Linux: sudo systemctl status mysql")
        return False


def check_dependencies():
    """Check if all required Python packages are installed"""
    print("\nChecking Python dependencies...")
    
    required_packages = {
        'mysql.connector': 'mysql-connector-python',
        'tkinter': 'tkinter (built-in)',
        'PIL': 'Pillow',
        'tkcalendar': 'tkcalendar'
    }
    
    missing_packages = []
    
    for package, name in required_packages.items():
        try:
            if package == 'tkinter':
                import tkinter
            elif package == 'PIL':
                import PIL
            elif package == 'mysql.connector':
                import mysql.connector
            elif package == 'tkcalendar':
                import tkcalendar
            print(f"✓ {name} is installed")
        except ImportError:
            print(f"✗ {name} is NOT installed")
            missing_packages.append(name)
    
    if missing_packages:
        print(f"\n⚠ Missing packages: {', '.join(missing_packages)}")
        print("\nInstall missing packages with:")
        print("pip install -r requirements.txt")
        return False
    
    return True


def initialize_database():
    """Initialize database and create tables"""
    print("\n" + "="*60)
    print("DATABASE INITIALIZATION")
    print("="*60)
    
    from database import db
    
    if db.initialize():
        print("\n✓ Database initialization completed successfully!")
        print("\nDefault admin account created:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\n⚠ Please change the default password after first login!")
        return True
    else:
        print("\n✗ Database initialization failed!")
        return False


def display_system_info():
    """Display system and configuration information"""
    print("\n" + "="*60)
    print("SYSTEM INFORMATION")
    print("="*60)
    print(f"Python Version: {sys.version}")
    print(f"Database Host: {DB_CONFIG['host']}")
    print(f"Database Name: {DB_CONFIG['database']}")
    print(f"Database User: {DB_CONFIG['user']}")
    print("="*60)


def main():
    """Main setup routine"""
    print("\n" + "="*60)
    print("     EMPLOYEE MANAGEMENT SYSTEM - SETUP")
    print("="*60)
    
    display_system_info()
    
    # Step 1: Check dependencies
    if not check_dependencies():
        print("\n❌ Setup failed: Missing dependencies")
        print("Please install required packages and try again.")
        sys.exit(1)
    
    # Step 2: Check MySQL connection
    if not check_mysql_connection():
        print("\n❌ Setup failed: Cannot connect to MySQL")
        print("Please check your MySQL installation and config.py settings.")
        sys.exit(1)
    
    # Step 3: Initialize database
    print("\nInitializing database...")
    response = input("This will create/update the database. Continue? (y/n): ")
    
    if response.lower() == 'y':
        if initialize_database():
            print("\n" + "="*60)
            print("✓ SETUP COMPLETED SUCCESSFULLY!")
            print("="*60)
            print("\nYou can now run the application:")
            print("  python main.py")
            print("\nDefault login credentials:")
            print("  Username: admin")
            print("  Password: admin123")
            print("="*60)
        else:
            print("\n❌ Setup failed during database initialization")
            sys.exit(1)
    else:
        print("\nSetup cancelled by user.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Unexpected error during setup: {str(e)}")
        sys.exit(1)
