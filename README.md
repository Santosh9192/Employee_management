# 📋 Employee Management System

<div align="center">

![Django](https://img.shields.io/badge/Django-5.2-green?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-blue?logo=postgresql&logoColor=white)
![DRF](https://img.shields.io/badge/DRF-3.15-red?logo=django&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?logo=bootstrap&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-SimpleJWT-orange?logo=jsonwebtokens&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Tests](https://img.shields.io/badge/Tests-4%20passing-brightgreen)

**A full-stack Employee Management System with REST API and responsive web interface**

[Live Demo](https://employee-management-bwjx.onrender.com) · [API Docs](https://employee-management-bwjx.onrender.com/api/docs/) · [Quick Start](#quick-start)

</div>

---

## 📑 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Web Interface](#web-interface)
- [Role-Based Access](#role-based-access)
- [Screenshots](#screenshots)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Production Deployment](#production-deployment)
- [Contributing](#contributing)
- [License](#license)

---

## 📖 Overview

Employee Management System is a **production-ready** full-stack web application designed to streamline HR operations. It provides a comprehensive REST API for backend integration and a modern, responsive web interface for end-users.

### Key Highlights

- ✅ **Complete CRUD** for Departments, Employees, Attendance, and Leave Requests
- ✅ **JWT Authentication** with token blacklisting on logout
- ✅ **Role-Based Access Control** (Admin, HR Manager, Employee)
- ✅ **Responsive Web UI** built with Bootstrap 5
- ✅ **Interactive API Docs** with Swagger and ReDoc
- ✅ **Production-Ready** with security headers, rate limiting, and logging

---

## ✨ Features

### Backend (REST API)

| Feature | Description |
|---------|-------------|
| 🔐 **Authentication** | JWT tokens with SimpleJWT + refresh token blacklisting |
| 👥 **Role-Based Access** | Admin (is_staff), HR Manager (group), Employee roles |
| 📊 **CRUD Operations** | Full create, read, update, delete for all entities |
| 🔍 **Filtering & Search** | Django-filter with query parameters |
| 📄 **Pagination** | Configurable page size (default: 10, max: 100) |
| 📝 **Validation** | Salary non-negative, date validation, leave overlap prevention |
| 📚 **API Docs** | Auto-generated Swagger/OpenAPI and ReDoc |
| 🧪 **Testing** | 4 automated tests with Django TestCase |
| 📤 **CSV Export** | Employee data export to CSV |
| 🏥 **Health Checks** | Production health monitoring endpoint |

### Frontend (Web Interface)

| Feature | Description |
|---------|-------------|
| 🎨 **Modern UI** | Bootstrap 5 with responsive design |
| 🔑 **JWT Auth** | Token-based authentication with localStorage |
| 🛡️ **Auth Guard** | Automatic redirect for unauthenticated users |
| 🔔 **Notifications** | Toast notifications for all actions |
| 🔎 **Live Search** | Real-time filtering on all list pages |
| 📱 **Mobile Ready** | Fully responsive on all screen sizes |
| 🎭 **Role-Based UI** | Dynamic button visibility based on user role |
| 📊 **Dashboard** | Statistics cards with real-time data |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Backend** | Django 5.2, Python 3.13 |
| **API** | Django REST Framework 3.15, SimpleJWT 5.4 |
| **Database** | PostgreSQL 18 |
| **Frontend** | Django Templates, Bootstrap 5, Vanilla JS |
| **Documentation** | drf-spectacular (Swagger/OpenAPI) |
| **Filtering** | Django-filter 24.3 |
| **Testing** | Django TestCase |
| **Production** | Gunicorn, WhiteNoise, Nginx |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- PostgreSQL 18+
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/your-username/Employee_Management_System.git
cd Employee_Management_System

# 2. Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
# or: venv\Scripts\activate  # Windows CMD

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your database credentials

# 5. Run migrations
python manage.py migrate

# 6. Create superuser (optional)
python manage.py createsuperuser

# 7. Start the server
python manage.py runserver
```

### Access the Application

#### 🌐 Live Deployment
| Service | URL |
|---------|-----|
| **Web Interface** | https://employee-management-bwjx.onrender.com |
| **Swagger UI** | https://employee-management-bwjx.onrender.com/api/docs/ |
| **ReDoc** | https://employee-management-bwjx.onrender.com/api/redoc/ |
| **Health Check** | https://employee-management-bwjx.onrender.com/api/dashboard/health/ |

#### 💻 Local Development
| Service | URL |
|---------|-----|
| **Web Interface** | http://127.0.0.1:8000 |
| **Swagger UI** | http://127.0.0.1:8000/api/docs/ |
| **ReDoc** | http://127.0.0.1:8000/api/redoc/ |
| **Health Check** | http://127.0.0.1:8000/api/dashboard/health/ |

---

## 📁 Project Structure

```
Employee_Management_System/
├── accounts/           # Authentication (register, login, profile)
├── attendance/         # Attendance records CRUD
├── config/             # Django settings & URLs
├── dashboard/          # Dashboard APIs & health checks
├── departments/        # Department CRUD
├── employees/          # Employee CRUD + export + detail
├── leaves/             # Leave requests + approval flow
├── templates/          # Django templates (Bootstrap 5)
├── web/                # Web views & URLs
├── static/             # CSS, JS, images
├── requirements.txt    # Python dependencies
├── .env.example        # Environment template
└── README.md           # This file
```

---

## 🔌 API Endpoints

### Authentication

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `POST` | `/api/auth/register/` | Register new user | Public |
| `POST` | `/api/auth/login/` | Login & get JWT tokens | Public |
| `POST` | `/api/auth/token/refresh/` | Refresh access token | Public |
| `POST` | `/api/auth/logout/` | Logout & blacklist token | 🔒 |
| `GET` | `/api/auth/profile/` | Get user profile | 🔒 |

### Departments

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/departments/` | List all departments | 🔒 |
| `POST` | `/api/departments/` | Create department | Admin/HR |
| `GET` | `/api/departments/{id}/` | Get department details | 🔒 |
| `PUT` | `/api/departments/{id}/` | Update department | Admin/HR |
| `PATCH` | `/api/departments/{id}/` | Partial update | Admin/HR |
| `DELETE` | `/api/departments/{id}/` | Delete department | Admin/HR |

### Employees

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/employees/` | List employees (paginated) | 🔒 |
| `POST` | `/api/employees/` | Create employee | Admin/HR |
| `GET` | `/api/employees/{id}/` | Get employee details | 🔒 |
| `PUT` | `/api/employees/{id}/` | Update employee | Admin/HR |
| `PATCH` | `/api/employees/{id}/` | Partial update | Admin/HR |
| `DELETE` | `/api/employees/{id}/` | Delete employee | Admin/HR |
| `GET` | `/api/employees/export/` | Export to CSV | 🔒 |

### Attendance

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/attendance/` | List attendance records | 🔒 |
| `POST` | `/api/attendance/` | Create attendance | Admin/HR |
| `GET` | `/api/attendance/{id}/` | Get attendance details | 🔒 |
| `PATCH` | `/api/attendance/{id}/` | Update attendance | Admin/HR |
| `DELETE` | `/api/attendance/{id}/` | Delete attendance | Admin/HR |

### Leave Requests

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/leaves/` | List leave requests | 🔒 |
| `POST` | `/api/leaves/` | Submit leave request | 🔒 |
| `GET` | `/api/leaves/{id}/` | Get leave details | 🔒 |
| `PATCH` | `/api/leaves/{id}/` | Update leave request | Admin/HR |
| `POST` | `/api/leaves/{id}/approve/` | Approve leave | Admin/HR |
| `POST` | `/api/leaves/{id}/reject/` | Reject leave | Admin/HR |
| `POST` | `/api/leaves/{id}/cancel/` | Cancel leave | 🔒 |

### Dashboard

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| `GET` | `/api/dashboard/overview/` | Overview statistics | 🔒 |
| `GET` | `/api/dashboard/departments/` | Department-wise counts | 🔒 |
| `GET` | `/api/dashboard/attendance/` | Today's attendance stats | 🔒 |
| `GET` | `/api/dashboard/leaves/` | Leave status counts | 🔒 |
| `GET` | `/api/dashboard/health/` | Health check | Public |
| `GET` | `/api/dashboard/system/` | System info | 🔒 |

---

## 🌐 Web Interface

The application includes a fully functional web interface served at `https://employee-management-bwjx.onrender.com/` (live) or `http://127.0.0.1:8000/` (local).

### Pages

| Route | Description |
|-------|-------------|
| `/` | Dashboard with statistics and recent leaves |
| `/login/` | User login form |
| `/register/` | User registration form |
| `/employees/` | Employee management with search |
| `/departments/` | Department management with search |
| `/attendance/` | Attendance records with search |
| `/leaves/` | Leave requests with approval actions |

### UI Features

- 📱 **Responsive** - Works on all devices
- 🔔 **Toast Notifications** - Success/error messages
- 🔎 **Live Search** - Real-time filtering
- 📋 **Modals** - For add/edit operations
- 🏷️ **Status Badges** - Color-coded status indicators
- 🎭 **Role-Based UI** - Dynamic button visibility

---

## 🔐 Role-Based Access

| Role | Permissions |
|------|-------------|
| **Admin** (is_staff) | Full access to all CRUD operations, approve/reject leaves |
| **HR Manager** (group) | Modify employee records, approve/reject leaves, view all data |
| **Employee** | View/edit own records, request leaves, cancel own pending leaves |

### How It Works

1. **Backend**: API endpoints enforce permissions via `IsAdminOrHR`, `IsEmployeeOwner`
2. **Frontend**: Buttons shown/hidden based on user role stored in localStorage
3. **Serializer**: Non-staff users cannot modify salary, department, or employment status

---

## 📸 Screenshots

The following screenshots showcase the web interface of the application.

### Dashboard
![Dashboard](screenshots/Screenshot%20(12).png)
> Statistics cards showing total employees, active employees, departments, and pending leaves. Recent leave requests table with status badges.

### Employees Page
![Employees Page](screenshots/Screenshot%20(13).png)
> Employee table with search, add/edit modal, and role-based action buttons.

### Departments Page
![Departments Page](screenshots/Screenshot%20(14).png)
> Department management with search and add/edit functionality.

### Attendance Page
![Attendance Page](screenshots/Screenshot%20(15).png)
> Attendance records with check-in/out times and status indicators.

### Leave Requests Page
![Leave Requests Page](screenshots/Screenshot%20(16).png)
> Leave requests with approve/reject/cancel actions (role-based).

### Login Page
![Login Page](screenshots/Screenshot%20(17).png)
> Clean login form with username and password fields.

### Register Page
![Register Page](screenshots/Screenshot%20(18).png)
> User registration form with validation.

### Dashboard Mobile View
![Dashboard Mobile](screenshots/Screenshot%20(19).png)
> Responsive mobile layout with stacked cards.

### API Documentation (Swagger)
![API Docs](screenshots/Screenshot%20(20).png)
> Interactive Swagger UI for API testing.

---

## 📚 API Documentation

- **Live Swagger UI**: https://employee-management-bwjx.onrender.com/api/docs/
- **Live ReDoc**: https://employee-management-bwjx.onrender.com/api/redoc/
- **Local Swagger UI**: http://127.0.0.1:8000/api/docs/
- **Local ReDoc**: http://127.0.0.1:8000/api/redoc/
- **OpenAPI Schema**: http://127.0.0.1:8000/api/schema/

The API documentation includes all endpoints, request/response models, and authentication requirements.

---

## 🧪 Testing

Run the test suite:

```bash
python manage.py test
```

All 4 tests pass. System check: no issues.

```bash
python manage.py check
# System check identified no issues (0 silenced).
```

---

## 🚀 Production Deployment

### Environment Setup

```env
DEBUG=False
ALLOWED_HOSTS=your-domain.com
SECRET_KEY=your-secure-secret-key
DB_NAME=employee_management
DB_USER=postgres
DB_PASSWORD=your-db-password
DB_HOST=localhost
DB_PORT=5432
```

### Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Run with Gunicorn

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 4 --timeout 120
```

### Nginx Configuration

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ {
        alias /path/to/project/staticfiles/;
    }
}
```

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is for demonstration and learning purposes.

---

## 👤 Author

**Employee Management System**

- Built with Django REST Framework and Bootstrap 5
- Designed for HR operations and employee management

---

<div align="center">

**⭐ Star this repository if you find it helpful!**

Made with ❤️ using Django 5.2 & Python 3.13

</div>