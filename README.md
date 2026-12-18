# Flask Login and Registration System

A web-based user authentication system developed using Python Flask, SQLite, HTML, and CSS. This project allows users to create accounts, log in securely, access a protected dashboard, and log out.

## Features

- User registration with username and email
- Duplicate email validation
- Password and confirm-password validation
- Secure password hashing using Werkzeug
- User login authentication
- Session management
- Protected user dashboard
- Logout functionality
- CSRF protection using Flask-WTF
- SQLite database integration
- Flash messages for user feedback

## Technologies Used

- **Backend:** Python, Flask
- **Database:** SQLite
- **ORM:** Flask-SQLAlchemy
- **Frontend:** HTML, CSS, JavaScript
- **Security:** Werkzeug, Flask-WTF

## Project Structure

```text
flask-login-system/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── templates/
│   ├── register.html
│   ├── login.html
│   └── dashboard.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Lavanyashekhar/flask-login-system.git
```

### 2. Navigate to the project folder

```bash
cd flask-login-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in your browser

Visit:

http://127.0.0.1:5000

## How It Works

1. **Registration:** Users create an account by entering their username, email, and password.
2. **Validation:** The application checks required fields, password confirmation, and duplicate email addresses.
3. **Password Security:** Passwords are hashed before being stored in the database.
4. **Login:** Registered users authenticate using their email and password.
5. **Dashboard:** Successfully authenticated users can access their personal dashboard.
6. **Logout:** Users can securely end their session.

## Database

This project uses SQLite with Flask-SQLAlchemy.

The database is created automatically when the application runs for the first time.

## Security

- Passwords are stored as password hashes rather than plain text.
- CSRF protection is enabled for form submissions.
- Session management is used to protect the dashboard.
- Database files and environment secrets are excluded from Git using `.gitignore`.

**Note:** This project is intended for learning and practice. Before production deployment, configure a strong secret key and use secure account-recovery and email-verification workflows.

## Future Improvements

- Email verification
- Secure forgot-password functionality
- User profile management
- Improved dashboard design
- Deployment to a cloud platform

## Author

**Lavanya A**

GitHub: [Lavanyashekhar](https://github.com/Lavanyashekhar)

## License

This project is created for educational and learning purposes.