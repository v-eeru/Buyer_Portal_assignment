# Buyer Portal – Project Explanation

# Overview
This project is a simple buyer portal where users can register, log in, and manage their favourite properties. The idea was to build a small full-stack application that covers authentication, database usage, and basic frontend interaction.

---

# Tech Stack
- Backend: Python (Flask)
- Frontend: HTML, CSS, JavaScript
- Database: SQLite

I chose Flask because it’s lightweight and easy to set up for small applications. SQLite was used since it doesn’t require any setup and is enough for this use case.

---

# How It Works

# 1. Registration & Login
Users can create an account using their name, email, and password.  
Passwords are not stored directly — they are hashed using bcrypt for security.

During login:
- The password is verified
- A JWT token is generated
- This token is used for accessing protected routes

---

# 2. Authentication & Authorization
After login, the token is stored in the browser (localStorage).

For every request like fetching or adding favourites:
- The token is sent in the request header
- The backend verifies the token
- The user ID is extracted from it

This ensures users can only access their own data.

---

# 3. Favourites Feature
Users can:
- Add a property to favourites
- Remove a property
- View their own list

Each favourite is linked to the user using `user_id`, so data stays separate per user.

---

# Database Design

# Users Table
- id
- name
- email (unique)
- password (hashed)
- role

# Favourites Table
- id
- user_id
- property_name

One user can have multiple favourites (one-to-many relationship).

---

# API Endpoints

- POST /register → create user  
- POST /login → authenticate  
- GET /favourites → get user data  
- POST /favourites → add property  
- DELETE /favourites/:id → remove property  

---

# Frontend Flow

- User logs in → token is stored  
- Dashboard loads user info and favourites  
- User can add/remove properties  
- UI updates dynamically using JavaScript  

---

# Some Decisions I Made

- Used JWT instead of sessions to keep things simple and stateless  
- Kept UI minimal and focused more on functionality  
- Added basic validation for better user experience  

---

# What I Learned

- How authentication works in real applications  
- How to connect frontend with backend APIs  
- Handling user-specific data securely  
- Structuring a small full-stack project  

---

# Future Improvements

- Better UI (maybe using React)
- Add proper property listings instead of manual input
- Deploy the project online
- Add more validations and error handling

---

# Final Thoughts

This project helped me understand how different parts of a full-stack application work together, especially authentication and API handling.