"""
Employee Management System - Main Application Entry Point
Professional GUI-based employee management with MySQL database integration
"""

import sys
import tkinter as tk
from tkinter import messagebox
from login import LoginWindow
from dashboard import MainDashboard
from database import db
from config import APP_CONFIG


def main():
    """Main application entry point"""
    print("=" * 60)
    print("      EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 60)
    print(f"Version: {APP_CONFIG['version']}")
    print("Starting application...\n")
    
    # Initialize database
    print("Initializing database...")
    try:
        if not db.initialize():
            messagebox.showerror(
                'Database Error',
                'Failed to initialize database.\n\n'
                'Please ensure MySQL is running and check your configuration in config.py'
            )
            sys.exit(1)
        print("✓ Database initialized successfully\n")
    except Exception as e:
        messagebox.showerror(
            'Database Error',
            f'Database initialization error:\n\n{str(e)}\n\n'
            'Please check your MySQL installation and config.py settings'
        )
        sys.exit(1)
    
    # Show login window
    print("Opening login window...")
    login = LoginWindow()
    user_data = login.show()
    
    # If login successful, show dashboard
    if user_data:
        print(f"\n✓ Login successful: {user_data['full_name']} ({user_data['role']})")
        print("Loading dashboard...\n")
        
        dashboard = MainDashboard(user_data)
        dashboard.run()
        
        print("\nApplication closed.")
    else:
        print("\nLogin cancelled or failed.")
    
    # Cleanup
    db.disconnect()
    print("Database connection closed.")
    print("\nThank you for using Employee Management System!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user")
        db.disconnect()
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error: {str(e)}")
        messagebox.showerror('Critical Error', f'An unexpected error occurred:\n\n{str(e)}')
        db.disconnect()
        sys.exit(1)
