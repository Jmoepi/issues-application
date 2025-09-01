from flask import Flask, render_template, request, redirect, url_for, flash, session, g
import sqlite3
from datetime import datetime
import os
from werkzeug.security import generate_password_hash, check_password_hash
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'your-secret-key-here')  # Change this in production

# Email configuration from environment variables
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', '587'))
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True').lower() == 'true'
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME', 'your-email@gmail.com')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD', 'your-app-password')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER', 'your-email@gmail.com')

def send_email_notification(to_email, issue_title, old_status, new_status, username):
    """Send email notification when issue status changes"""
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = app.config['MAIL_DEFAULT_SENDER']
        msg['To'] = to_email
        msg['Subject'] = f'Issue Status Updated: {issue_title}'
        
        # Email body
        body = f"""
        Hello {username},
        
        Your issue has been updated:
        
        Issue: {issue_title}
        Status changed from: {old_status}
        New status: {new_status}
        
        You can view your issues at: http://localhost:5000
        
        Best regards,
        Issue Tracker Team
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email
        server = smtplib.SMTP(app.config['MAIL_SERVER'], app.config['MAIL_PORT'])
        server.starttls()
        server.login(app.config['MAIL_USERNAME'], app.config['MAIL_PASSWORD'])
        text = msg.as_string()
        server.sendmail(app.config['MAIL_DEFAULT_SENDER'], to_email, text)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Email sending failed: {e}")
        return False

def get_db_connection():
    conn = sqlite3.connect('issues.db')
    conn.row_factory = sqlite3.Row
    return conn

# Database setup
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('admin','client')),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Ensure email column exists on users table (for existing databases)
    cursor.execute("PRAGMA table_info(users)")
    user_columns = [row[1] for row in cursor.fetchall()]
    if 'email' not in user_columns:
        cursor.execute('ALTER TABLE users ADD COLUMN email TEXT')
        # Update existing admin user with a default email
        cursor.execute('UPDATE users SET email = ? WHERE username = ?', ('admin@example.com', 'admin'))

    # Issues table (initial create without assuming columns)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Open',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Ensure user_id column exists on issues
    cursor.execute("PRAGMA table_info(issues)")
    columns = [row[1] for row in cursor.fetchall()]
    if 'user_id' not in columns:
        cursor.execute('ALTER TABLE issues ADD COLUMN user_id INTEGER')

    # Seed admin user if not exists
    cursor.execute('SELECT id FROM users WHERE username = ?', ('admin',))
    admin = cursor.fetchone()
    if not admin:
        cursor.execute(
            'INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)',
            (
                'admin',
                'admin@example.com',
                generate_password_hash('admin123'),
                'admin'
            )
        )

    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

@app.before_request
def load_logged_in_user():
    user_id = session.get('user_id')
    if user_id is None:
        g.user = None
    else:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, email, role FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        g.user = user

@app.context_processor
def inject_user():
    is_admin = bool(g.get('user') and g.user['role'] == 'admin')
    return {
        'current_user': g.get('user'),
        'is_admin': is_admin,
        'logged_in': bool(g.get('user'))
    }

def login_required(view):
    from functools import wraps
    @wraps(view)
    def wrapped_view(**kwargs):
        if g.get('user') is None:
            flash('Please log in to continue.', 'error')
            return redirect(url_for('login'))
        return view(**kwargs)
    return wrapped_view

def admin_required(view):
    from functools import wraps
    @wraps(view)
    def wrapped_view(**kwargs):
        if g.get('user') is None or g.user['role'] != 'admin':
            flash('Admin access required.', 'error')
            return redirect(url_for('index'))
        return view(**kwargs)
    return wrapped_view

@app.route('/')
@login_required
def index():
    """Home page - list issues based on role with filtering"""
    # Get filter parameters
    status_filter = request.args.get('status', '')
    title_filter = request.args.get('title', '')
    date_from = request.args.get('date_from', '')
    date_to = request.args.get('date_to', '')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Build the base query based on role
    if g.user['role'] == 'admin':
        base_query = '''
            SELECT i.id, i.title, i.description, i.status, i.created_at, 
                   u.username, u.email 
            FROM issues i 
            LEFT JOIN users u ON i.user_id = u.id 
            WHERE 1=1
        '''
        params = []
    else:
        base_query = 'SELECT id, title, description, status, created_at FROM issues WHERE user_id = ?'
        params = [g.user['id']]
    
    # Add filters
    if status_filter:
        base_query += ' AND status = ?'
        params.append(status_filter)
    
    if title_filter:
        base_query += ' AND title LIKE ?'
        params.append(f'%{title_filter}%')
    
    if date_from:
        base_query += ' AND date(i.created_at) >= ?'
        params.append(date_from)
    
    if date_to:
        base_query += ' AND date(i.created_at) <= ?'
        params.append(date_to)
    
    # Add ordering
    base_query += ' ORDER BY i.created_at DESC'
    
    cursor.execute(base_query, params)
    issues = cursor.fetchall()
    conn.close()

    issues_list = []
    for issue in issues:
        if g.user['role'] == 'admin':
            issues_list.append({
                'id': issue['id'],
                'title': issue['title'],
                'description': issue['description'],
                'status': issue['status'],
                'created_at': issue['created_at'],
                'username': issue['username'],
                'email': issue['email']
            })
        else:
            issues_list.append({
                'id': issue['id'],
                'title': issue['title'],
                'description': issue['description'],
                'status': issue['status'],
                'created_at': issue['created_at']
            })

    # Pass current filter values to template
    filters = {
        'status': status_filter,
        'title': title_filter,
        'date_from': date_from,
        'date_to': date_to
    }

    return render_template('index.html', issues=issues_list, filters=filters)

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_issue():
    """Add a new issue"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        
        if not title:
            flash('Title is required!', 'error')
            return render_template('add_issue.html')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO issues (title, description, user_id) VALUES (?, ?, ?)', (title, description, g.user['id']))
        conn.commit()
        conn.close()
        
        flash('Issue added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_issue.html')

@app.route('/update_status/<int:issue_id>', methods=['POST'])
@admin_required
def update_status(issue_id):
    """Update the status of an issue"""
    new_status = request.form.get('status')
    
    if new_status not in ['Open', 'In Progress', 'Resolved', 'Closed']:
        flash('Invalid status!', 'error')
        return redirect(url_for('index'))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get the current status and issue details
    cursor.execute('SELECT status, title, user_id FROM issues WHERE id = ?', (issue_id,))
    issue = cursor.fetchone()
    
    if not issue:
        flash('Issue not found!', 'error')
        return redirect(url_for('index'))
    
    old_status = issue['status']
    
    # Update the status
    cursor.execute('UPDATE issues SET status = ? WHERE id = ?', (new_status, issue_id))
    
    # Get user email for notification
    cursor.execute('SELECT username, email FROM users WHERE id = ?', (issue['user_id'],))
    user = cursor.fetchone()
    
    conn.commit()
    conn.close()
    
    # Send email notification if status actually changed
    if old_status != new_status and user and user['email']:
        send_email_notification(
            user['email'], 
            issue['title'], 
            old_status, 
            new_status, 
            user['username']
        )
    
    flash('Status updated successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/delete/<int:issue_id>', methods=['POST'])
@admin_required
def delete_issue(issue_id):
    """Delete an issue"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM issues WHERE id = ?', (issue_id,))
    conn.commit()
    conn.close()
    
    flash('Issue deleted successfully!', 'success')
    return redirect(url_for('index'))

# Authentication routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        if not username or not password:
            flash('Username and password are required.', 'error')
            return render_template('login.html')

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, password_hash, role FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session.clear()
            session['user_id'] = user['id']
            flash('Logged in successfully.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials.', 'error')
            return render_template('login.html')

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    session.clear()
    flash('Logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm = request.form.get('confirm_password', '')

        if not username or not email or not password:
            flash('Username, email and password are required.', 'error')
            return render_template('register.html')
        if password != confirm:
            flash('Passwords do not match.', 'error')
            return render_template('register.html')
        
        # Basic email validation
        if '@' not in email or '.' not in email:
            flash('Please enter a valid email address.', 'error')
            return render_template('register.html')

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO users (username, email, password_hash, role) VALUES (?, ?, ?, ?)',
                (username, email, generate_password_hash(password), 'client')
            )
            conn.commit()
            conn.close()
        except sqlite3.IntegrityError:
            flash('Username or email already exists.', 'error')
            return render_template('register.html')

        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)
