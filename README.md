# Issue Tracker - South Africa

A minimal, clean issue tracking application built with Flask and SQLite, designed for use in South Africa with potential for monetization. Features role-based access control with admin and client roles.

## Features

- ✅ **Role-Based Access Control**: Admin and client roles with different permissions
- ✅ **User Authentication**: Secure login/logout system with password hashing
- ✅ **Email Notifications**: Automatic email alerts when issue status changes
- ✅ **Admin Features**: View all issues, update status, delete issues
- ✅ **Client Features**: Add issues and view only their own issues
- ✅ **Add Issues**: Create new issues with title and description
- ✅ **List Issues**: View issues based on user role
- ✅ **Update Status**: Change issue status (Open, In Progress, Resolved, Closed)
- ✅ **Delete Issues**: Remove issues with confirmation (admin only)
- ✅ **Filter Issues**: Filter by status, title, and date range
- ✅ **Responsive Design**: Works on desktop and mobile devices
- ✅ **Clean UI**: Modern, professional interface
- ✅ **Flash Messages**: User feedback for all actions

## User Roles

### Admin Role
- **Full Access**: View all issues from all users
- **Manage Issues**: Update status and delete any issue
- **System Management**: Complete control over the issue tracking system

### Client Role
- **Limited Access**: View only their own submitted issues
- **Submit Issues**: Create new issues with title and description
- **Track Status**: Monitor the status of their submitted issues
- **No Management**: Cannot update or delete issues

## Tech Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite (built-in, no setup required)
- **Authentication**: Session-based with password hashing
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with modern design principles

## Installation & Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download the project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd issue-tracker-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Copy the example configuration file
   cp config.env.example .env
   
   # Edit .env with your actual email settings
   # See Email Configuration section below
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:5000`

6. **Login or Register**
   - **Default Admin**: username `admin`, password `admin123`
   - **New Users**: Register as clients with email address, or create additional admin accounts
   - **Email Required**: All new registrations require a valid email address

## Usage

### Authentication
1. **Login**: Use existing credentials or register a new account
2. **Register**: Create a new client account (admin accounts can be created directly in database)
3. **Logout**: Click logout to end your session

### Adding an Issue (Clients)
1. Login as a client
2. Click "Add Issue" in the navigation
3. Fill in the title (required) and description (optional)
4. Click "Create Issue"

### Managing Issues (Admins)
- **View All**: See issues from all users on the home page
- **Submitter Info**: View username and email of who submitted each issue
- **Update Status**: Use the dropdown in the Actions column
- **Email Notifications**: Automatic emails sent to users when status changes
- **Delete**: Click the red "Delete" button (with confirmation)

### Viewing Issues (Clients)
- **View Own**: Only see issues you've submitted
- **Track Status**: Monitor status changes made by admins
- **Email Notifications**: Receive automatic emails when issue status is updated
- **No Actions**: Cannot modify or delete issues

### Issue Statuses
- **Open**: New issues awaiting attention
- **In Progress**: Issues currently being worked on
- **Resolved**: Issues that have been fixed
- **Closed**: Issues that are completed and closed

## Project Structure

```
issue-tracker-app/
├── app.py              # Main Flask application with auth & RBAC
├── requirements.txt    # Python dependencies
├── config.env.example  # Example environment configuration
├── .gitignore         # Git ignore rules for sensitive files
├── README.md          # This file
├── templates/         # HTML templates
│   ├── base.html      # Base template with navigation
│   ├── index.html     # Home page (issues list)
│   ├── add_issue.html # Add issue form
│   ├── login.html     # Login form
│   └── register.html  # Registration form
└── static/           # Static files
    └── style.css     # CSS styling
```

## Database Schema

The application uses SQLite with two main tables:

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin','client')),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Issues Table
```sql
CREATE TABLE issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'Open',
    user_id INTEGER,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Email Configuration

The application includes automatic email notifications when issue status changes. To enable email functionality:

### Setup Instructions

1. **Create Environment File**
   ```bash
   # Copy the example configuration file
   cp config.env.example .env
   ```

2. **Configure Email Settings**
   - Edit the `.env` file with your email provider details
   - Follow the instructions in the file for your specific email provider
   - **Never commit the .env file to version control**

3. **Gmail Setup (Recommended for Testing)**
   - Enable 2-factor authentication on your Gmail account
   - Generate an App Password: Google Account → Security → App Passwords
   - Use the generated app password in your `.env` file

4. **Email Notification Features**
   - Automatic notifications when admins update issue status
   - Personalized emails with issue details and status changes
   - Professional email templates with clear information

### Security Features
- **Environment Variables**: All sensitive configuration is stored in `.env` file
- **Git Ignore**: `.env` file is automatically excluded from version control
- **No Hardcoded Secrets**: No passwords or API keys in source code

## Security Features

- **Password Hashing**: Passwords are securely hashed using Werkzeug
- **Session Management**: Secure session handling with configurable secret key
- **Role-Based Access**: Route protection based on user roles
- **SQL Injection Protection**: Parameterized queries prevent SQL injection
- **CSRF Protection**: Form-based protection against cross-site request forgery
- **Environment Variables**: Sensitive configuration stored in `.env` file
- **Git Security**: `.env` file automatically excluded from version control

## Default Admin Account

The application automatically creates a default admin account on first run:
- **Username**: `admin`
- **Password**: `admin123`

**⚠️ Important**: Change these credentials immediately after first login for security.

## Monetization Opportunities

This application is designed with future monetization in mind:

### Potential Revenue Streams
1. **Freemium Model**: Free for basic use, paid for advanced features
2. **Usage Limits**: Charge after X issues per month per client
3. **Premium Features**: Advanced reporting, team collaboration
4. **Support Services**: Priority support for paid users
5. **API Access**: Charge for API usage by other applications
6. **Multi-tenant**: Charge per organization/company

### Implementation Ideas
- User authentication and accounts ✅
- Issue limits per user/organization
- Advanced filtering and search
- Export functionality (PDF, Excel)
- Email notifications
- Team collaboration features
- Payment integration (PayFast, PayPal)

## South Africa Considerations

The application is designed with South African users in mind:

- **Simple Interface**: Easy to use for various technical skill levels
- **Responsive Design**: Works well on mobile devices (important for SA market)
- **Lightweight**: Minimal bandwidth usage
- **Localizable**: Structure supports future multi-language support
- **Accessibility**: Keyboard navigation and screen reader friendly
- **Role-Based**: Supports business hierarchy common in SA companies

## Development

### Running in Development Mode
```bash
python app.py
```
The app runs in debug mode by default, which enables:
- Auto-reload on code changes
- Detailed error messages
- Debug toolbar

### Production Deployment
For production deployment:
1. Change the secret key in `app.py` (line 7)
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Set up a proper database (PostgreSQL, MySQL)
4. Configure environment variables
5. Set up HTTPS
6. Implement proper session storage (Redis, database)

## Contributing

This is a minimal implementation that can be extended based on specific needs. Feel free to:
- Add new features
- Improve the UI/UX
- Add tests
- Optimize performance
- Add localization support
- Enhance security features

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository or contact the development team.

---

**Built with ❤️ for South Africa**

