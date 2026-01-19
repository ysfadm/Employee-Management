"""
Authentication and Login GUI Module
Professional login interface with validation
"""

import tkinter as tk
from tkinter import ttk, messagebox
import hashlib
from database import db
from config import APP_CONFIG


class LoginWindow:
    """Modern login window with authentication"""
    
    def __init__(self):
        self.window = tk.Tk()
        self.window.title(f"{APP_CONFIG['title']} - Login")
        self.window.geometry('450x550')
        self.window.resizable(False, False)
        self.window.configure(bg='#ffffff')
        
        self.user_data = None
        self.setup_ui()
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
        """Setup login interface"""
        # Header Frame
        header_frame = tk.Frame(self.window, bg=APP_CONFIG['theme_color'], height=120)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text='Employee Management\nSystem',
            font=(APP_CONFIG['font_family'], 24, 'bold'),
            bg=APP_CONFIG['theme_color'],
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Main Frame
        main_frame = tk.Frame(self.window, bg='#ffffff')
        main_frame.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Welcome Text
        welcome_label = tk.Label(
            main_frame,
            text='Welcome Back!',
            font=(APP_CONFIG['font_family'], 18, 'bold'),
            bg='#ffffff',
            fg=APP_CONFIG['theme_color']
        )
        welcome_label.pack(pady=(0, 5))
        
        subtitle_label = tk.Label(
            main_frame,
            text='Please login to continue',
            font=(APP_CONFIG['font_family'], 10),
            bg='#ffffff',
            fg='#7f8c8d'
        )
        subtitle_label.pack(pady=(0, 30))
        
        # Username Field
        username_label = tk.Label(
            main_frame,
            text='Username',
            font=(APP_CONFIG['font_family'], 11, 'bold'),
            bg='#ffffff',
            fg=APP_CONFIG['theme_color']
        )
        username_label.pack(anchor='w', pady=(0, 5))
        
        self.username_entry = tk.Entry(
            main_frame,
            font=(APP_CONFIG['font_family'], 12),
            relief='flat',
            bd=0,
            highlightthickness=2,
            highlightbackground='#dcdde1',
            highlightcolor=APP_CONFIG['accent_color']
        )
        self.username_entry.pack(fill='x', ipady=10)
        self.username_entry.focus()
        
        # Password Field
        password_label = tk.Label(
            main_frame,
            text='Password',
            font=(APP_CONFIG['font_family'], 11, 'bold'),
            bg='#ffffff',
            fg=APP_CONFIG['theme_color']
        )
        password_label.pack(anchor='w', pady=(20, 5))
        
        self.password_entry = tk.Entry(
            main_frame,
            font=(APP_CONFIG['font_family'], 12),
            show='●',
            relief='flat',
            bd=0,
            highlightthickness=2,
            highlightbackground='#dcdde1',
            highlightcolor=APP_CONFIG['accent_color']
        )
        self.password_entry.pack(fill='x', ipady=10)
        
        # Login Button
        login_btn = tk.Button(
            main_frame,
            text='LOGIN',
            font=(APP_CONFIG['font_family'], 12, 'bold'),
            bg=APP_CONFIG['accent_color'],
            fg='white',
            relief='flat',
            cursor='hand2',
            command=self.login
        )
        login_btn.pack(fill='x', pady=(30, 0), ipady=12)
        
        # Bind Enter key
        self.window.bind('<Return>', lambda e: self.login())
        
        # Footer
        footer_label = tk.Label(
            main_frame,
            text='Default credentials: admin / admin123',
            font=(APP_CONFIG['font_family'], 9),
            bg='#ffffff',
            fg='#95a5a6'
        )
        footer_label.pack(side='bottom', pady=(20, 0))
    
    def login(self):
        """Handle login authentication"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        if not username or not password:
            messagebox.showwarning('Input Error', 'Please enter both username and password')
            return
        
        # Connect to database
        if not db.connect():
            messagebox.showerror('Database Error', 'Could not connect to database.\nPlease check your configuration.')
            return
        
        # Verify credentials
        user = db.verify_user(username, password)
        
        if user:
            self.user_data = user
            self.window.destroy()
        else:
            messagebox.showerror('Login Failed', 'Invalid username or password')
            self.password_entry.delete(0, tk.END)
    
    def show(self):
        """Display login window and return user data"""
        self.window.mainloop()
        return self.user_data


if __name__ == "__main__":
    login = LoginWindow()
    user = login.show()
    if user:
        print(f"Logged in as: {user['full_name']} ({user['role']})")
