
# ❤️ LifeFlow – Blood Bank Management System

LifeFlow is a web-based Blood Bank Management System developed using Python and Flask. It helps manage donor registrations, blood inventory, and blood requests through a simple and user-friendly interface.

## Features

- Donor registration with input validation
- Blood inventory management
- Blood request submission
- Admin login authentication
- Admin dashboard
- Search donors by blood group
- Approve or reject blood requests
- Update available blood stock
- SQLite database integration

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2
- python-dotenv

## Project Structure

```text
Blood Bank Management System/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── inventory.html
│   ├── request.html
│   ├── admin.html
│   └── admin_login.html
│
└── static/
    └── style.css
```

## Installation and Setup

1. Clone the repository.

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder and configure:

   ```text
   SECRET_KEY=your_secret_key
   ADMIN_USERNAME=your_admin_username
   ADMIN_PASSWORD=your_admin_password
   ```

4. Initialize the database:

   ```bash
   python database.py
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open your browser and visit:

   http://127.0.0.1:5000/

## Database

The application uses SQLite to store donor information, blood inventory, and blood requests.

## Purpose

This project was developed as a learning project to practice Python web development, Flask routing, database operations, form handling, and authentication.
