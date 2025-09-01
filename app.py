from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Database setup
def init_db():
    conn = sqlite3.connect('issues.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'Open',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

@app.route('/')
def index():
    """Home page - list all issues"""
    conn = sqlite3.connect('issues.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM issues ORDER BY created_at DESC')
    issues = cursor.fetchall()
    conn.close()
    
    # Convert to list of dictionaries for easier template handling
    issues_list = []
    for issue in issues:
        issues_list.append({
            'id': issue[0],
            'title': issue[1],
            'description': issue[2],
            'status': issue[3],
            'created_at': issue[4]
        })
    
    return render_template('index.html', issues=issues_list)

@app.route('/add', methods=['GET', 'POST'])
def add_issue():
    """Add a new issue"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        
        if not title:
            flash('Title is required!', 'error')
            return render_template('add_issue.html')
        
        conn = sqlite3.connect('issues.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO issues (title, description) VALUES (?, ?)', (title, description))
        conn.commit()
        conn.close()
        
        flash('Issue added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_issue.html')

@app.route('/update_status/<int:issue_id>', methods=['POST'])
def update_status(issue_id):
    """Update the status of an issue"""
    new_status = request.form.get('status')
    
    if new_status not in ['Open', 'In Progress', 'Resolved', 'Closed']:
        flash('Invalid status!', 'error')
        return redirect(url_for('index'))
    
    conn = sqlite3.connect('issues.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE issues SET status = ? WHERE id = ?', (new_status, issue_id))
    conn.commit()
    conn.close()
    
    flash('Status updated successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/delete/<int:issue_id>', methods=['POST'])
def delete_issue(issue_id):
    """Delete an issue"""
    conn = sqlite3.connect('issues.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM issues WHERE id = ?', (issue_id,))
    conn.commit()
    conn.close()
    
    flash('Issue deleted successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
