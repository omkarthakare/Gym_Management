# Gym Management System

**Live Demo:** [https://gym-management-omega-five.vercel.app/](https://gym-management-omega-five.vercel.app/)  
*(Click here to redirect to the deployed project.)*

A Django web application for managing gym memberships, member details, membership durations, and personal trainer selections.

## Features
- Track member information (name, age, city)
- Manage membership durations: **Monthly**, **Quarterly**, **Half-Yearly**, and **Annual**
- Personal trainer selection and assignment
- Responsive UI built with Bootstrap

## Tech Stack
- **Backend:** Python 3.15, Django 6.1
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite3
- **Deployment:** Vercel

## Project Structure
```text
gym_mgmt/
├── members/          # Member management app
├── gym_mgmt/         # Project settings & configuration
├── db.sqlite3        # SQLite database (local)
├── manage.py         # Django management script
└── requirements.txt  # Python dependencies
```

## Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/omkarthakare/gym_mgmt.git](https://github.com/omkarthakare/gym_mgmt.git)
   cd gym_mgmt
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations and start the server**
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser.

## Author
- **Omkar Thakare** — [@omkarthakare](https://github.com/omkarthakare)
