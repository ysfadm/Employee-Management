"""
Main Dashboard GUI Module
Professional dashboard with navigation and employee management
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config import APP_CONFIG, DEPARTMENTS, POSITIONS
from employee_operations import EmployeeManager
from database import db
import re


class MainDashboard:
    """Main application dashboard"""
    
    def __init__(self, user_data):
        self.user_data = user_data
        self.window = tk.Tk()
        self.window.title(APP_CONFIG['title'])
        self.window.geometry(APP_CONFIG['window_size'])
        self.window.configure(bg=APP_CONFIG['bg_color'])
        
        # Variables
        self.search_var = tk.StringVar()
        self.filter_var = tk.StringVar(value='all')
        
        self.setup_ui()
        self.load_employees()
        self.center_window()
    
    def center_window(self):
        """Center window on screen"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_ui(self):
        """Setup main dashboard interface"""
        # Top Bar
        self.create_top_bar()
        
        # Main Container
        main_container = tk.Frame(self.window, bg=APP_CONFIG['bg_color'])
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left Sidebar
        self.create_sidebar(main_container)
        
        # Right Content Area
        self.create_content_area(main_container)
    
    def create_top_bar(self):
        """Create top navigation bar"""
        top_bar = tk.Frame(self.window, bg=APP_CONFIG['theme_color'], height=70)
        top_bar.pack(fill='x')
        top_bar.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            top_bar,
            text=APP_CONFIG['title'],
            font=(APP_CONFIG['font_family'], 18, 'bold'),
            bg=APP_CONFIG['theme_color'],
            fg='white'
        )
        title_label.pack(side='left', padx=20)
        
        # User Info
        user_frame = tk.Frame(top_bar, bg=APP_CONFIG['theme_color'])
        user_frame.pack(side='right', padx=20)
        
        user_label = tk.Label(
            user_frame,
            text=f"Welcome, {self.user_data['full_name']}",
            font=(APP_CONFIG['font_family'], 11),
            bg=APP_CONFIG['theme_color'],
            fg='white'
        )
        user_label.pack(side='left', padx=(0, 15))
        
        role_label = tk.Label(
            user_frame,
            text=f"Role: {self.user_data['role'].upper()}",
            font=(APP_CONFIG['font_family'], 9),
            bg=APP_CONFIG['accent_color'],
            fg='white',
            padx=10,
            pady=5
        )
        role_label.pack(side='left', padx=(0, 15))
        
        logout_btn = tk.Button(
            user_frame,
            text='Logout',
            font=(APP_CONFIG['font_family'], 10),
            bg=APP_CONFIG['warning_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=15,
            pady=5,
            command=self.logout
        )
        logout_btn.pack(side='left')
    
    def create_sidebar(self, parent):
        """Create left sidebar with statistics and quick actions"""
        sidebar = tk.Frame(parent, bg='white', width=280)
        sidebar.pack(side='left', fill='y', padx=(0, 20))
        sidebar.pack_propagate(False)
        
        # Statistics Section
        stats_label = tk.Label(
            sidebar,
            text='Quick Statistics',
            font=(APP_CONFIG['font_family'], 14, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        )
        stats_label.pack(pady=(20, 15), padx=20, anchor='w')
        
        # Total Employees Card
        total_emp = EmployeeManager.get_total_employees()
        self.create_stat_card(sidebar, 'Total Employees', str(total_emp), APP_CONFIG['accent_color'])
        
        # Active Employees
        self.create_stat_card(sidebar, 'Active', str(total_emp), APP_CONFIG['success_color'])
        
        # Departments
        dept_stats = EmployeeManager.get_department_statistics()
        self.create_stat_card(sidebar, 'Departments', str(len(dept_stats)), '#9b59b6')
        
        # Quick Actions
        actions_label = tk.Label(
            sidebar,
            text='Quick Actions',
            font=(APP_CONFIG['font_family'], 14, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        )
        actions_label.pack(pady=(30, 15), padx=20, anchor='w')
        
        # Action Buttons
        actions = [
            ('+ Add Employee', self.add_employee_dialog, APP_CONFIG['success_color']),
            ('📊 View Reports', self.show_reports, APP_CONFIG['accent_color']),
            ('🔄 Refresh Data', self.load_employees, '#34495e')
        ]
        
        for text, command, color in actions:
            btn = tk.Button(
                sidebar,
                text=text,
                font=(APP_CONFIG['font_family'], 11),
                bg=color,
                fg='white',
                relief='flat',
                cursor='hand2',
                command=command
            )
            btn.pack(fill='x', padx=20, pady=5, ipady=10)
    
    def create_stat_card(self, parent, title, value, color):
        """Create statistics card"""
        card = tk.Frame(parent, bg=color, bd=0)
        card.pack(fill='x', padx=20, pady=5)
        
        value_label = tk.Label(
            card,
            text=value,
            font=(APP_CONFIG['font_family'], 24, 'bold'),
            bg=color,
            fg='white'
        )
        value_label.pack(pady=(15, 5))
        
        title_label = tk.Label(
            card,
            text=title,
            font=(APP_CONFIG['font_family'], 10),
            bg=color,
            fg='white'
        )
        title_label.pack(pady=(0, 15))
    
    def create_content_area(self, parent):
        """Create main content area with employee table"""
        content = tk.Frame(parent, bg='white')
        content.pack(side='left', fill='both', expand=True)
        
        # Header
        header = tk.Frame(content, bg='white')
        header.pack(fill='x', padx=20, pady=20)
        
        tk.Label(
            header,
            text='Employee Management',
            font=(APP_CONFIG['font_family'], 16, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        ).pack(side='left')
        
        # Search and Filter Frame
        search_frame = tk.Frame(content, bg='white')
        search_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        # Search Entry
        search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=(APP_CONFIG['font_family'], 11),
            relief='flat',
            bd=0,
            highlightthickness=2,
            highlightbackground='#dcdde1',
            highlightcolor=APP_CONFIG['accent_color']
        )
        search_entry.pack(side='left', fill='x', expand=True, ipady=8)
        
        # Search Button
        search_btn = tk.Button(
            search_frame,
            text='Search',
            font=(APP_CONFIG['font_family'], 10),
            bg=APP_CONFIG['accent_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=20,
            command=self.search_employees
        )
        search_btn.pack(side='left', padx=(10, 0), ipady=8)
        
        # Filter Dropdown
        filter_options = ['All Fields', 'Name', 'Department', 'Email']
        filter_combo = ttk.Combobox(
            search_frame,
            textvariable=self.filter_var,
            values=['all', 'name', 'department', 'email'],
            state='readonly',
            width=15,
            font=(APP_CONFIG['font_family'], 10)
        )
        filter_combo.pack(side='left', padx=(10, 0))
        
        # Table Frame
        table_frame = tk.Frame(content, bg='white')
        table_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # Scrollbars
        y_scrollbar = ttk.Scrollbar(table_frame, orient='vertical')
        y_scrollbar.pack(side='right', fill='y')
        
        x_scrollbar = ttk.Scrollbar(table_frame, orient='horizontal')
        x_scrollbar.pack(side='bottom', fill='x')
        
        # Treeview
        columns = ('ID', 'Name', 'Email', 'Phone', 'Department', 'Position', 'Salary', 'Status')
        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            xscrollcommand=x_scrollbar.set,
            height=15
        )
        
        y_scrollbar.config(command=self.tree.yview)
        x_scrollbar.config(command=self.tree.xview)
        
        # Configure columns
        column_widths = {'ID': 50, 'Name': 150, 'Email': 180, 'Phone': 120, 
                        'Department': 130, 'Position': 130, 'Salary': 100, 'Status': 80}
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=column_widths[col], anchor='center')
        
        self.tree.pack(fill='both', expand=True)
        
        # Style
        style = ttk.Style()
        style.configure('Treeview', font=(APP_CONFIG['font_family'], 10), rowheight=30)
        style.configure('Treeview.Heading', font=(APP_CONFIG['font_family'], 11, 'bold'))
        
        # Context Menu
        self.tree.bind('<Button-3>', self.show_context_menu)
        self.tree.bind('<Double-1>', self.view_employee_details)
    
    def load_employees(self):
        """Load all employees into table"""
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Fetch employees
        employees = EmployeeManager.get_all_employees()
        
        if employees:
            for emp in employees:
                full_name = f"{emp['first_name']} {emp['last_name']}"
                self.tree.insert('', 'end', values=(
                    emp['employee_id'],
                    full_name,
                    emp['email'],
                    emp['phone'] or 'N/A',
                    emp['department'],
                    emp['position'],
                    f"${emp['salary']:,.2f}",
                    emp['employment_status']
                ))
    
    def search_employees(self):
        """Search employees based on criteria"""
        search_term = self.search_var.get().strip()
        filter_by = self.filter_var.get()
        
        # Clear table
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not search_term:
            self.load_employees()
            return
        
        # Search
        employees = EmployeeManager.search_employees(search_term, filter_by)
        
        if employees:
            for emp in employees:
                full_name = f"{emp['first_name']} {emp['last_name']}"
                self.tree.insert('', 'end', values=(
                    emp['employee_id'],
                    full_name,
                    emp['email'],
                    emp['phone'] or 'N/A',
                    emp['department'],
                    emp['position'],
                    f"${emp['salary']:,.2f}",
                    emp['employment_status']
                ))
        else:
            messagebox.showinfo('Search Results', 'No employees found matching your criteria')
    
    def show_context_menu(self, event):
        """Show right-click context menu"""
        # Select row under cursor
        row_id = self.tree.identify_row(event.y)
        if row_id:
            self.tree.selection_set(row_id)
            
            # Create context menu
            menu = tk.Menu(self.window, tearoff=0)
            menu.add_command(label='View Details', command=self.view_employee_details)
            menu.add_command(label='Edit Employee', command=self.edit_employee_dialog)
            menu.add_separator()
            menu.add_command(label='Update Salary', command=self.update_salary_dialog)
            menu.add_separator()
            menu.add_command(label='Delete Employee', command=self.delete_employee)
            
            menu.post(event.x_root, event.y_root)
    
    def add_employee_dialog(self):
        """Open dialog to add new employee"""
        dialog = tk.Toplevel(self.window)
        dialog.title('Add New Employee')
        dialog.geometry('600x700')
        dialog.resizable(False, False)
        dialog.configure(bg='white')
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (300)
        y = (dialog.winfo_screenheight() // 2) - (350)
        dialog.geometry(f'600x700+{x}+{y}')
        
        # Header
        header = tk.Frame(dialog, bg=APP_CONFIG['accent_color'], height=60)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text='Add New Employee',
            font=(APP_CONFIG['font_family'], 16, 'bold'),
            bg=APP_CONFIG['accent_color'],
            fg='white'
        ).pack(pady=15)
        
        # Form Frame with Scrollbar
        canvas = tk.Canvas(dialog, bg='white')
        scrollbar = ttk.Scrollbar(dialog, orient='vertical', command=canvas.yview)
        form_frame = tk.Frame(canvas, bg='white')
        
        form_frame.bind(
            '<Configure>',
            lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
        )
        
        canvas.create_window((0, 0), window=form_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        scrollbar.pack(side='right', fill='y')
        
        # Form Fields
        fields = {}
        
        def create_field(label, row, field_type='entry', values=None):
            tk.Label(
                form_frame,
                text=label,
                font=(APP_CONFIG['font_family'], 10, 'bold'),
                bg='white'
            ).grid(row=row, column=0, sticky='w', pady=10, padx=(0, 10))
            
            if field_type == 'entry':
                entry = tk.Entry(form_frame, font=(APP_CONFIG['font_family'], 10), width=35)
                entry.grid(row=row, column=1, pady=10)
                return entry
            elif field_type == 'combobox':
                combo = ttk.Combobox(form_frame, values=values, font=(APP_CONFIG['font_family'], 10), width=33, state='readonly')
                combo.grid(row=row, column=1, pady=10)
                return combo
            elif field_type == 'text':
                text = tk.Text(form_frame, font=(APP_CONFIG['font_family'], 10), width=35, height=3)
                text.grid(row=row, column=1, pady=10)
                return text
        
        fields['first_name'] = create_field('First Name *', 0)
        fields['last_name'] = create_field('Last Name *', 1)
        fields['email'] = create_field('Email *', 2)
        fields['phone'] = create_field('Phone', 3)
        fields['date_of_birth'] = create_field('Date of Birth (YYYY-MM-DD)', 4)
        fields['gender'] = create_field('Gender', 5, 'combobox', ['Male', 'Female', 'Other'])
        fields['department'] = create_field('Department *', 6, 'combobox', DEPARTMENTS)
        fields['position'] = create_field('Position *', 7, 'combobox', POSITIONS)
        fields['salary'] = create_field('Salary *', 8)
        fields['hire_date'] = create_field('Hire Date (YYYY-MM-DD) *', 9)
        fields['employment_status'] = create_field('Status', 10, 'combobox', ['Active', 'Inactive', 'On Leave'])
        fields['emergency_contact'] = create_field('Emergency Contact', 11)
        fields['emergency_phone'] = create_field('Emergency Phone', 12)
        fields['address'] = create_field('Address', 13, 'text')
        
        # Set defaults
        fields['employment_status'].set('Active')
        fields['hire_date'].insert(0, datetime.now().strftime('%Y-%m-%d'))
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.grid(row=14, column=0, columnspan=2, pady=20)
        
        def save_employee():
            # Validate required fields
            required = ['first_name', 'last_name', 'email', 'department', 'position', 'salary', 'hire_date']
            for field in required:
                value = fields[field].get() if hasattr(fields[field], 'get') else fields[field].get('1.0', 'end-1c')
                if not value.strip():
                    messagebox.showwarning('Validation Error', f'{field.replace("_", " ").title()} is required')
                    return
            
            # Validate email
            email = fields['email'].get().strip()
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
                messagebox.showwarning('Validation Error', 'Invalid email format')
                return
            
            # Validate salary
            try:
                salary = float(fields['salary'].get().strip())
                if salary < 0:
                    raise ValueError
            except:
                messagebox.showwarning('Validation Error', 'Salary must be a valid number')
                return
            
            # Prepare data
            employee_data = {
                'first_name': fields['first_name'].get().strip(),
                'last_name': fields['last_name'].get().strip(),
                'email': email,
                'phone': fields['phone'].get().strip() or None,
                'date_of_birth': fields['date_of_birth'].get().strip() or None,
                'gender': fields['gender'].get() or None,
                'address': fields['address'].get('1.0', 'end-1c').strip() or None,
                'department': fields['department'].get(),
                'position': fields['position'].get(),
                'salary': salary,
                'hire_date': fields['hire_date'].get().strip(),
                'employment_status': fields['employment_status'].get() or 'Active',
                'emergency_contact': fields['emergency_contact'].get().strip() or None,
                'emergency_phone': fields['emergency_phone'].get().strip() or None
            }
            
            # Save to database
            if EmployeeManager.add_employee(employee_data, self.user_data['user_id']):
                messagebox.showinfo('Success', 'Employee added successfully!')
                dialog.destroy()
                self.load_employees()
            else:
                messagebox.showerror('Error', 'Failed to add employee. Email may already exist.')
        
        tk.Button(
            btn_frame,
            text='Save Employee',
            font=(APP_CONFIG['font_family'], 11, 'bold'),
            bg=APP_CONFIG['success_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=30,
            pady=10,
            command=save_employee
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='Cancel',
            font=(APP_CONFIG['font_family'], 11),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=30,
            pady=10,
            command=dialog.destroy
        ).pack(side='left', padx=10)
    
    def view_employee_details(self, event=None):
        """View detailed employee information"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Selection Error', 'Please select an employee')
            return
        
        employee_id = self.tree.item(selected[0])['values'][0]
        employee = EmployeeManager.get_employee_by_id(employee_id)
        
        if not employee:
            messagebox.showerror('Error', 'Employee not found')
            return
        
        # Create details window
        details_window = tk.Toplevel(self.window)
        details_window.title('Employee Details')
        details_window.geometry('500x600')
        details_window.configure(bg='white')
        details_window.resizable(False, False)
        
        # Center window
        details_window.update_idletasks()
        x = (details_window.winfo_screenwidth() // 2) - 250
        y = (details_window.winfo_screenheight() // 2) - 300
        details_window.geometry(f'500x600+{x}+{y}')
        
        # Header
        header = tk.Frame(details_window, bg=APP_CONFIG['accent_color'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text=f"{employee['first_name']} {employee['last_name']}",
            font=(APP_CONFIG['font_family'], 18, 'bold'),
            bg=APP_CONFIG['accent_color'],
            fg='white'
        ).pack(pady=10)
        
        tk.Label(
            header,
            text=f"{employee['position']} - {employee['department']}",
            font=(APP_CONFIG['font_family'], 11),
            bg=APP_CONFIG['accent_color'],
            fg='white'
        ).pack()
        
        # Details Frame
        details_frame = tk.Frame(details_window, bg='white')
        details_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        def add_detail(label, value, row):
            tk.Label(
                details_frame,
                text=label,
                font=(APP_CONFIG['font_family'], 10, 'bold'),
                bg='white',
                fg=APP_CONFIG['theme_color']
            ).grid(row=row, column=0, sticky='w', pady=8)
            
            tk.Label(
                details_frame,
                text=str(value) if value else 'N/A',
                font=(APP_CONFIG['font_family'], 10),
                bg='white',
                fg='#34495e'
            ).grid(row=row, column=1, sticky='w', pady=8, padx=(20, 0))
        
        add_detail('Employee ID:', employee['employee_id'], 0)
        add_detail('Email:', employee['email'], 1)
        add_detail('Phone:', employee['phone'], 2)
        add_detail('Date of Birth:', employee['date_of_birth'], 3)
        add_detail('Gender:', employee['gender'], 4)
        add_detail('Salary:', f"${employee['salary']:,.2f}", 5)
        add_detail('Hire Date:', employee['hire_date'], 6)
        add_detail('Status:', employee['employment_status'], 7)
        add_detail('Emergency Contact:', employee['emergency_contact'], 8)
        add_detail('Emergency Phone:', employee['emergency_phone'], 9)
        
        # Address
        tk.Label(
            details_frame,
            text='Address:',
            font=(APP_CONFIG['font_family'], 10, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        ).grid(row=10, column=0, sticky='nw', pady=8)
        
        tk.Label(
            details_frame,
            text=employee['address'] or 'N/A',
            font=(APP_CONFIG['font_family'], 10),
            bg='white',
            fg='#34495e',
            wraplength=300,
            justify='left'
        ).grid(row=10, column=1, sticky='w', pady=8, padx=(20, 0))
        
        # Close button
        tk.Button(
            details_window,
            text='Close',
            font=(APP_CONFIG['font_family'], 11),
            bg=APP_CONFIG['theme_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=40,
            pady=10,
            command=details_window.destroy
        ).pack(pady=(0, 20))
    
    def edit_employee_dialog(self):
        """Open dialog to edit employee"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Selection Error', 'Please select an employee to edit')
            return
        
        employee_id = self.tree.item(selected[0])['values'][0]
        employee = EmployeeManager.get_employee_by_id(employee_id)
        
        if not employee:
            messagebox.showerror('Error', 'Employee not found')
            return
        
        # Similar to add_employee_dialog but with pre-filled data
        dialog = tk.Toplevel(self.window)
        dialog.title('Edit Employee')
        dialog.geometry('600x700')
        dialog.resizable(False, False)
        dialog.configure(bg='white')
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 300
        y = (dialog.winfo_screenheight() // 2) - 350
        dialog.geometry(f'600x700+{x}+{y}')
        
        # Header
        header = tk.Frame(dialog, bg=APP_CONFIG['accent_color'], height=60)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text=f'Edit Employee: {employee["first_name"]} {employee["last_name"]}',
            font=(APP_CONFIG['font_family'], 16, 'bold'),
            bg=APP_CONFIG['accent_color'],
            fg='white'
        ).pack(pady=15)
        
        # Form Frame with Scrollbar
        canvas = tk.Canvas(dialog, bg='white')
        scrollbar = ttk.Scrollbar(dialog, orient='vertical', command=canvas.yview)
        form_frame = tk.Frame(canvas, bg='white')
        
        form_frame.bind(
            '<Configure>',
            lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
        )
        
        canvas.create_window((0, 0), window=form_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        scrollbar.pack(side='right', fill='y')
        
        # Form Fields (same as add dialog)
        fields = {}
        
        def create_field(label, row, field_type='entry', values=None, default=''):
            tk.Label(
                form_frame,
                text=label,
                font=(APP_CONFIG['font_family'], 10, 'bold'),
                bg='white'
            ).grid(row=row, column=0, sticky='w', pady=10, padx=(0, 10))
            
            if field_type == 'entry':
                entry = tk.Entry(form_frame, font=(APP_CONFIG['font_family'], 10), width=35)
                entry.insert(0, default)
                entry.grid(row=row, column=1, pady=10)
                return entry
            elif field_type == 'combobox':
                combo = ttk.Combobox(form_frame, values=values, font=(APP_CONFIG['font_family'], 10), width=33, state='readonly')
                combo.set(default)
                combo.grid(row=row, column=1, pady=10)
                return combo
            elif field_type == 'text':
                text = tk.Text(form_frame, font=(APP_CONFIG['font_family'], 10), width=35, height=3)
                text.insert('1.0', default)
                text.grid(row=row, column=1, pady=10)
                return text
        
        fields['first_name'] = create_field('First Name *', 0, default=employee['first_name'])
        fields['last_name'] = create_field('Last Name *', 1, default=employee['last_name'])
        fields['email'] = create_field('Email *', 2, default=employee['email'])
        fields['phone'] = create_field('Phone', 3, default=employee['phone'] or '')
        fields['date_of_birth'] = create_field('Date of Birth (YYYY-MM-DD)', 4, default=str(employee['date_of_birth']) if employee['date_of_birth'] else '')
        fields['gender'] = create_field('Gender', 5, 'combobox', ['Male', 'Female', 'Other'], default=employee['gender'] or '')
        fields['department'] = create_field('Department *', 6, 'combobox', DEPARTMENTS, default=employee['department'])
        fields['position'] = create_field('Position *', 7, 'combobox', POSITIONS, default=employee['position'])
        fields['salary'] = create_field('Salary *', 8, default=str(employee['salary']))
        fields['employment_status'] = create_field('Status', 9, 'combobox', ['Active', 'Inactive', 'On Leave'], default=employee['employment_status'])
        fields['emergency_contact'] = create_field('Emergency Contact', 10, default=employee['emergency_contact'] or '')
        fields['emergency_phone'] = create_field('Emergency Phone', 11, default=employee['emergency_phone'] or '')
        fields['address'] = create_field('Address', 12, 'text', default=employee['address'] or '')
        
        # Buttons
        btn_frame = tk.Frame(form_frame, bg='white')
        btn_frame.grid(row=13, column=0, columnspan=2, pady=20)
        
        def update_employee():
            # Validate required fields
            required = ['first_name', 'last_name', 'email', 'department', 'position', 'salary']
            for field in required:
                value = fields[field].get() if hasattr(fields[field], 'get') else fields[field].get('1.0', 'end-1c')
                if not value.strip():
                    messagebox.showwarning('Validation Error', f'{field.replace("_", " ").title()} is required')
                    return
            
            # Validate email
            email = fields['email'].get().strip()
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
                messagebox.showwarning('Validation Error', 'Invalid email format')
                return
            
            # Validate salary
            try:
                salary = float(fields['salary'].get().strip())
                if salary < 0:
                    raise ValueError
            except:
                messagebox.showwarning('Validation Error', 'Salary must be a valid number')
                return
            
            # Prepare data
            employee_data = {
                'first_name': fields['first_name'].get().strip(),
                'last_name': fields['last_name'].get().strip(),
                'email': email,
                'phone': fields['phone'].get().strip() or None,
                'date_of_birth': fields['date_of_birth'].get().strip() or None,
                'gender': fields['gender'].get() or None,
                'address': fields['address'].get('1.0', 'end-1c').strip() or None,
                'department': fields['department'].get(),
                'position': fields['position'].get(),
                'salary': salary,
                'employment_status': fields['employment_status'].get() or 'Active',
                'emergency_contact': fields['emergency_contact'].get().strip() or None,
                'emergency_phone': fields['emergency_phone'].get().strip() or None
            }
            
            # Update in database
            if EmployeeManager.update_employee(employee_id, employee_data):
                messagebox.showinfo('Success', 'Employee updated successfully!')
                dialog.destroy()
                self.load_employees()
            else:
                messagebox.showerror('Error', 'Failed to update employee')
        
        tk.Button(
            btn_frame,
            text='Update Employee',
            font=(APP_CONFIG['font_family'], 11, 'bold'),
            bg=APP_CONFIG['success_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=30,
            pady=10,
            command=update_employee
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='Cancel',
            font=(APP_CONFIG['font_family'], 11),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=30,
            pady=10,
            command=dialog.destroy
        ).pack(side='left', padx=10)
    
    def update_salary_dialog(self):
        """Open dialog to update employee salary"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Selection Error', 'Please select an employee')
            return
        
        employee_id = self.tree.item(selected[0])['values'][0]
        employee = EmployeeManager.get_employee_by_id(employee_id)
        
        if not employee:
            messagebox.showerror('Error', 'Employee not found')
            return
        
        # Create dialog
        dialog = tk.Toplevel(self.window)
        dialog.title('Update Salary')
        dialog.geometry('400x300')
        dialog.resizable(False, False)
        dialog.configure(bg='white')
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 200
        y = (dialog.winfo_screenheight() // 2) - 150
        dialog.geometry(f'400x300+{x}+{y}')
        
        # Content
        tk.Label(
            dialog,
            text=f"Update Salary for {employee['first_name']} {employee['last_name']}",
            font=(APP_CONFIG['font_family'], 14, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        ).pack(pady=20)
        
        tk.Label(
            dialog,
            text=f"Current Salary: ${employee['salary']:,.2f}",
            font=(APP_CONFIG['font_family'], 12),
            bg='white',
            fg='#34495e'
        ).pack(pady=10)
        
        # New salary
        tk.Label(
            dialog,
            text='New Salary:',
            font=(APP_CONFIG['font_family'], 10, 'bold'),
            bg='white'
        ).pack(pady=(20, 5))
        
        new_salary_entry = tk.Entry(dialog, font=(APP_CONFIG['font_family'], 12), width=20)
        new_salary_entry.pack()
        
        # Reason
        tk.Label(
            dialog,
            text='Reason:',
            font=(APP_CONFIG['font_family'], 10, 'bold'),
            bg='white'
        ).pack(pady=(15, 5))
        
        reason_entry = tk.Entry(dialog, font=(APP_CONFIG['font_family'], 10), width=35)
        reason_entry.pack()
        
        def save_salary():
            try:
                new_salary = float(new_salary_entry.get().strip())
                if new_salary < 0:
                    raise ValueError
            except:
                messagebox.showwarning('Validation Error', 'Please enter a valid salary amount')
                return
            
            reason = reason_entry.get().strip()
            if not reason:
                reason = 'Salary adjustment'
            
            if EmployeeManager.update_salary(employee_id, new_salary, reason, self.user_data['user_id']):
                messagebox.showinfo('Success', 'Salary updated successfully!')
                dialog.destroy()
                self.load_employees()
            else:
                messagebox.showerror('Error', 'Failed to update salary')
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg='white')
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame,
            text='Update',
            font=(APP_CONFIG['font_family'], 10, 'bold'),
            bg=APP_CONFIG['success_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=25,
            pady=8,
            command=save_salary
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='Cancel',
            font=(APP_CONFIG['font_family'], 10),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            cursor='hand2',
            padx=25,
            pady=8,
            command=dialog.destroy
        ).pack(side='left', padx=10)
    
    def delete_employee(self):
        """Delete selected employee"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning('Selection Error', 'Please select an employee to delete')
            return
        
        employee_id = self.tree.item(selected[0])['values'][0]
        employee_name = self.tree.item(selected[0])['values'][1]
        
        # Confirm deletion
        if messagebox.askyesno('Confirm Delete', 
                               f'Are you sure you want to delete {employee_name}?\n\nThis action cannot be undone.'):
            if EmployeeManager.delete_employee(employee_id):
                messagebox.showinfo('Success', 'Employee deleted successfully')
                self.load_employees()
            else:
                messagebox.showerror('Error', 'Failed to delete employee')
    
    def show_reports(self):
        """Show reports and statistics"""
        # Create reports window
        reports_window = tk.Toplevel(self.window)
        reports_window.title('Reports & Analytics')
        reports_window.geometry('800x600')
        reports_window.configure(bg='white')
        
        # Header
        header = tk.Frame(reports_window, bg=APP_CONFIG['theme_color'], height=60)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text='Reports & Analytics',
            font=(APP_CONFIG['font_family'], 16, 'bold'),
            bg=APP_CONFIG['theme_color'],
            fg='white'
        ).pack(pady=15)
        
        # Content Frame
        content = tk.Frame(reports_window, bg='white')
        content.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Department Statistics
        tk.Label(
            content,
            text='Employee Distribution by Department',
            font=(APP_CONFIG['font_family'], 14, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        ).pack(pady=(0, 20))
        
        dept_stats = EmployeeManager.get_department_statistics()
        
        if dept_stats:
            for dept in dept_stats:
                dept_frame = tk.Frame(content, bg='#ecf0f1')
                dept_frame.pack(fill='x', pady=5)
                
                tk.Label(
                    dept_frame,
                    text=dept['department'],
                    font=(APP_CONFIG['font_family'], 11, 'bold'),
                    bg='#ecf0f1',
                    fg=APP_CONFIG['theme_color']
                ).pack(side='left', padx=15, pady=10)
                
                tk.Label(
                    dept_frame,
                    text=f"{dept['count']} employees",
                    font=(APP_CONFIG['font_family'], 10),
                    bg='#ecf0f1',
                    fg='#34495e'
                ).pack(side='right', padx=15, pady=10)
        
        # Recent Hires
        tk.Label(
            content,
            text='Recent Hires',
            font=(APP_CONFIG['font_family'], 14, 'bold'),
            bg='white',
            fg=APP_CONFIG['theme_color']
        ).pack(pady=(30, 20))
        
        recent = EmployeeManager.get_recent_hires(5)
        
        if recent:
            for emp in recent:
                emp_frame = tk.Frame(content, bg='#e8f8f5')
                emp_frame.pack(fill='x', pady=3)
                
                tk.Label(
                    emp_frame,
                    text=f"{emp['first_name']} {emp['last_name']}",
                    font=(APP_CONFIG['font_family'], 10, 'bold'),
                    bg='#e8f8f5',
                    fg=APP_CONFIG['theme_color']
                ).pack(side='left', padx=15, pady=8)
                
                tk.Label(
                    emp_frame,
                    text=f"{emp['position']} | Hired: {emp['hire_date']}",
                    font=(APP_CONFIG['font_family'], 9),
                    bg='#e8f8f5',
                    fg='#34495e'
                ).pack(side='right', padx=15, pady=8)
    
    def logout(self):
        """Logout and return to login screen"""
        if messagebox.askyesno('Logout', 'Are you sure you want to logout?'):
            db.disconnect()
            self.window.destroy()
    
    def run(self):
        """Start the dashboard"""
        self.window.mainloop()


if __name__ == "__main__":
    # Test with dummy user
    test_user = {
        'user_id': 1,
        'username': 'admin',
        'full_name': 'Administrator',
        'role': 'admin'
    }
    
    if db.connect():
        dashboard = MainDashboard(test_user)
        dashboard.run()
