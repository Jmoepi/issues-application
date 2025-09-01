# Issue Tracker - South Africa

A minimal, clean issue tracking application built with Flask and SQLite, designed for use in South Africa with potential for monetization.

## Features

- ✅ **Add Issues**: Create new issues with title and description
- ✅ **List Issues**: View all issues in a clean, organized table
- ✅ **Update Status**: Change issue status (Open, In Progress, Resolved, Closed)
- ✅ **Delete Issues**: Remove issues with confirmation
- ✅ **Responsive Design**: Works on desktop and mobile devices
- ✅ **Clean UI**: Modern, professional interface
- ✅ **Flash Messages**: User feedback for all actions

## Tech Stack

- **Backend**: Flask (Python web framework)
- **Database**: SQLite (built-in, no setup required)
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

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## Usage

### Adding an Issue
1. Click "Add Issue" in the navigation
2. Fill in the title (required) and description (optional)
3. Click "Create Issue"

### Managing Issues
- **View**: All issues are displayed on the home page
- **Update Status**: Use the dropdown in the Actions column
- **Delete**: Click the red "Delete" button (with confirmation)

### Issue Statuses
- **Open**: New issues awaiting attention
- **In Progress**: Issues currently being worked on
- **Resolved**: Issues that have been fixed
- **Closed**: Issues that are completed and closed

## Project Structure

```
issue-tracker-app/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── templates/         # HTML templates
│   ├── base.html      # Base template with navigation
│   ├── index.html     # Home page (issues list)
│   └── add_issue.html # Add issue form
└── static/           # Static files
    └── style.css     # CSS styling
```

## Database Schema

The application uses SQLite with a simple `issues` table:

```sql
CREATE TABLE issues (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'Open',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

## Monetization Opportunities

This application is designed with future monetization in mind:

### Potential Revenue Streams
1. **Freemium Model**: Free for basic use, paid for advanced features
2. **Usage Limits**: Charge after X issues per month
3. **Premium Features**: Advanced reporting, team collaboration
4. **Support Services**: Priority support for paid users
5. **API Access**: Charge for API usage by other applications

### Implementation Ideas
- User authentication and accounts
- Issue limits per user/organization
- Advanced filtering and search
- Export functionality (PDF, Excel)
- Email notifications
- Team collaboration features

## South Africa Considerations

The application is designed with South African users in mind:

- **Simple Interface**: Easy to use for various technical skill levels
- **Responsive Design**: Works well on mobile devices (important for SA market)
- **Lightweight**: Minimal bandwidth usage
- **Localizable**: Structure supports future multi-language support
- **Accessibility**: Keyboard navigation and screen reader friendly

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
1. Change the secret key in `app.py`
2. Use a production WSGI server (Gunicorn, uWSGI)
3. Set up a proper database (PostgreSQL, MySQL)
4. Configure environment variables
5. Set up HTTPS

## Contributing

This is a minimal implementation that can be extended based on specific needs. Feel free to:
- Add new features
- Improve the UI/UX
- Add tests
- Optimize performance
- Add localization support

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository or contact the development team.

---

**Built with ❤️ for South Africa**

