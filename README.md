# Employee Management API (Django REST + JWT)

A fully functional **Employee Management System** built using **Django REST Framework** with **JWT Authentication**.  
This API allows authenticated users to manage Departments, Roles, and Employees with complete CRUD operations, search, filtering, and role-based access control.

---

## 🚀 Features

- **JWT Authentication** (Login, Signup, Token Refresh)
- **Role-based access control** (admin / employee)
- CRUD for:
  - Departments
  - Roles
  - Employees
- Search & ordering for employees
- Automatic assignment of logged-in user to employee records
- Data validation for phone, email, salary, and bonus
- Fully browsable DRF API
- Swagger/OpenAPI documentation

---

## 🛠 Tech Stack

- **Backend**: Django, Django REST Framework
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: PostgreSQL / SQLite (configurable)
- **Docs**: drf-yasg (Swagger UI)

---

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/employee-management-drf.git
cd employee-management-drf


#2.Create & activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate



#3.Install dependencies
pip install -r requirements.txt


#4.Run the development server
python manage.py runserver


