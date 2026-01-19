"""
Configuration file for Employee Management System
Loads settings from environment variables when available.
"""

import os

from dotenv import load_dotenv


# Load environment variables from .env if present
load_dotenv()


# Database Configuration (falls back to defaults if .env is missing)
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'employee_management'),
}

# Application Configuration
APP_CONFIG = {
    'title': 'Employee Management System',
    'version': '1.0.0',
    'window_size': '1200x700',
    'theme_color': '#2c3e50',
    'accent_color': '#3498db',
    'success_color': '#27ae60',
    'warning_color': '#e74c3c',
    'bg_color': '#ecf0f1',
    'font_family': 'Segoe UI',
}

# User Roles
ROLES = {
    'ADMIN': 'admin',
    'MANAGER': 'manager',
    'HR': 'hr'
}

# Department List
DEPARTMENTS = [
    'IT',
    'Human Resources',
    'Finance',
    'Marketing',
    'Sales',
    'Operations',
    'Customer Service',
    'Research & Development'
]

# Position List
POSITIONS = [
    'Manager',
    'Team Lead',
    'Senior Developer',
    'Developer',
    'Junior Developer',
    'Analyst',
    'Specialist',
    'Coordinator',
    'Assistant'
]
