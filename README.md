RBAC Django + MongoDB Project

This project implements **Role-Based Access Control (RBAC)** using **Django + MongoDB**.  
It allows multiple user roles (Admin, Manager, Staff, User) with restricted access to pages.

---

## 🚀 Features
- User Registration & Login
- Role-Based Dashboard
- Authentication with Django
- MongoDB as the Database
- Admin Panel for managing users

---

## 🛠 Requirements
Before running this project, install the following:

- **Python** (recommended: 3.10 or 3.11)  
  ⚠ Djongo is not stable on Python 3.13+
- **MongoDB Community Server** (running on `localhost:27017`)
- **pip** (Python package manager)
- **Virtual Environment** (recommended)

---

## 📥 Setup Instructions

### 1. Extract / Clone Project
If you received a ZIP, extract it.  
Or if from GitHub:
```bash
2. Create Virtual Environment
python -m venv venv
Activate it:
Windows:

pip install Django==4.2
pip install djongo==1.3.6
pip install pymongo==3.12.3
pip install pytz
4. Database Configuration
Make sure MongoDB server is running.
The default configuration in settings.py:

✅ Quick Start (Shortcut)
python -m venv venv
venv\Scripts\activate   # (Windows)
pip install Django==4.2 djongo==1.3.6 pymongo==3.12.3 pytz
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
Then visit 👉 http://127.0.0.1:8000/