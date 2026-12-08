# Lovely Tracker – Multi-Salon Management & Customer Booking System

Lovely Tracker is a full-stack web application designed to manage multiple salons and simplify customer appointment booking.

The platform provides separate access for Super Admins, Shop Owners, Employees, and Customers. It helps salon owners manage their shops, employees, services, appointments, billing, inventory, and business reports from one place.

## 🚀 Project Objectives

- Manage multiple salons through a single platform.
- Provide role-based access for different users.
- Allow customers to discover salons and book appointments.
- Help shop owners manage employees, services, and business operations.
- Provide centralized salon approval and monitoring for Super Admins.

## 👥 User Roles

### 1. Super Admin
- Manage shop registrations and approvals.
- Manage shop owners, employees, and customers.
- Monitor appointments and platform activities.
- View platform analytics and reports.
- Manage product requests, reviews, and complaints.

### 2. Shop Owner
- Manage shop profile and working hours.
- Add and manage employees.
- Manage services and pricing.
- Track employee attendance and availability.
- Manage appointments and customer details.
- Generate invoices and manage payments.
- Track inventory, expenses, revenue, and profit.

### 3. Shop Employee
- Access employee dashboard.
- Manage attendance and work status.
- View assigned appointments.
- Update service progress.
- View customer and appointment details.

### 4. Customer
- Register and log in.
- Search salons by location and category.
- View salon services and pricing.
- Book and manage appointments.
- View booking history and invoices.
- Submit ratings and reviews.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| React.js | Frontend |
| Tailwind CSS | UI Styling |
| Python | Backend Language |
| Flask | REST API |
| PostgreSQL | Database |
| Flask-SQLAlchemy | ORM |
| Flask-Migrate | Database Migrations |
| JWT | Authentication |
| Docker | Containerization |
| Git & GitHub | Version Control |
| Google Maps API | Salon Location Integration |

## 📁 Project Structure

```text
Lovely-Tracker/
│
├── app.py
├── docker-compose.yml
├── requirements.txt
├── .gitignore
├── .env
│
├── .venv/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   └── utils/
│
├── frontend/
│
└── README.md
```

*The folder structure will be expanded as development progresses.*

## ⚙️ Current Development Progress

### Day 1 – Project Initialization

- Created Lovely Tracker project repository.
- Configured Python virtual environment.
- Installed Flask.
- Created initial Flask application.
- Implemented Home API.
- Implemented Health Check API.
- Configured PostgreSQL using Docker.
- Connected Flask application with PostgreSQL.
- Created `.env` and `.gitignore`.
- Pushed initial backend code to GitHub.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome API |
| GET | `/api/health` | Application and database health check |

### Database Configuration

- Database: `lovely_tracker`
- Database: PostgreSQL 16
- Docker Container: `lovely_tracker_db`
- Host Port: `5435`

## ▶️ Local Setup

### 1. Clone Repository

```bash
git clone https://github.com/Prasanna-20740/Lovely-Tracker.git
cd Lovely-Tracker
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file:

```env
DATABASE_URL=postgresql://lovely_user:lovely_dev_password@localhost:5435/lovely_tracker
FLASK_DEBUG=True
```

### 6. Start PostgreSQL Using Docker

```bash
docker compose up -d db
```

### 7. Run Flask Application

```bash
python app.py
```

Backend URL:

```text
http://127.0.0.1:5001
```

Health Check:

```text
http://127.0.0.1:5001/api/health
```

## 🔐 Security

- Environment variables for sensitive configuration.
- Password hashing planned for authentication.
- JWT-based authentication planned.
- Role-based authorization planned.
- Shop-wise data isolation planned.

## 🗓️ Development Roadmap

The project is planned as a 60-day development journey.

- Phase 1: Project Foundations
- Phase 2: Database & Authentication
- Phase 3: Multi-Tenant Backend
- Phase 4: Shop & Employee Management
- Phase 5: Appointment Booking
- Phase 6: Billing & Business Management
- Phase 7: Admin & Customer Features
- Phase 8: React Frontend Development
- Phase 9: Frontend and Backend Integration
- Phase 10: Testing, Security & Deployment

## 📌 Project Status

**Current Status:** Day 1 Completed – Backend Initialization and PostgreSQL Connection.

This project is actively under development.

## 👨‍💻 Developer

**Prasanna P**

GitHub: https://github.com/Prasanna-20740

LinkedIn: https://www.linkedin.com/in/prasanna-p20/

Portfolio: https://prasanna-p.vercel.app/

---

*Lovely Tracker – Simplifying Salon Management and Customer Bookings.*
