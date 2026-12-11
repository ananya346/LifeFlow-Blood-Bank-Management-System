
# LifeFlow – Blood Bank Management System

A web-based Blood Bank Management System developed using Python and Flask to manage blood donors, blood inventory, and blood requests efficiently.

## Features

- Donor Registration
- Blood Inventory Management
- Blood Request Submission
- Admin Login and Dashboard
- Search Donors by Blood Group
- Approve or Reject Blood Requests
- Update Blood Stock
- SQLite Database Integration

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2
- python-dotenv

## Project Structure

```text
LifeFlow/
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
└── static/
    └── style.css
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/ananya346/LifeFlow-Blood-Bank-Management-System.git
```

2. Open the project folder:

```bash
cd LifeFlow-Blood-Bank-Management-System
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and configure:

```env
SECRET_KEY=your_secret_key
ADMIN_USERNAME=admin
ADMIN_PASSWORD=your_admin_password
```

5. Initialize the database:

```bash
python database.py
```

6. Run the application:

```bash
python app.py
```

7. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Purpose

This project was developed to demonstrate practical skills in Python, Flask, database management, backend development, and web application development.

## Author

Ananya Mewara

