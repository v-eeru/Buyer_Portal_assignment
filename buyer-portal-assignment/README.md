# Buyer Portal – Full Stack Assignment

# Features
- User Registration and Login (JWT Authentication)
- Secure password hashing (bcrypt)
- Buyer Dashboard
- Add and Remove Favourite Properties
- Protected routes (user-specific data access)

# Tech Stack
- Backend: Python (Flask)
- Frontend: HTML, CSS, JavaScript
- Database: SQLite

# How to Run

1. Install dependencies:
pip install flask bcrypt pyjwt

2. Run the app:
python app.py

3. Open browser:
http://127.0.0.1:5000

# User Flow
1. Register a new user
2. Login with credentials
3. Add favourite properties
4. Remove properties from favourites

# Notes
- Passwords are securely hashed
- JWT is used for authentication
- Users can only access their own data

# Testing

The APIs were tested using Postman to verify:
- User registration
- Login functionality
- JWT authentication
- Add/remove favourites

The database (SQLite) was also checked to ensure data is stored correctly for users and favourites.