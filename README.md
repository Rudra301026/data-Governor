# Data Governor - Enterprise Data Intelligence Platform

## Overview
This project is a migration of the Data Governor frontend to a robust **Flask + MySQL** backend. It features secure JWT authentication, role-based access control (RBAC), and persistent data storage for users, projects, and organization settings.

## Tech Stack
- **Backend**: Python Flask
- **Database**: MySQL (SQLAlchemy ORM)
- **Authentication**: JWT + Bcrypt
- **Frontend**: React (embedded in Jinja2 templates) + TailwindCSS

## Prerequisites
- Python 3.9+
- MySQL Server

## Setup Instructions

### 1. Database Configuration
1.  Ensure MySQL is running.
2.  Create a database named `data_governor` (or update `.env` with your preferred name).
    ```sql
    CREATE DATABASE data_governor;
    ```
3.  Update the `.env` file with your MySQL credentials:
    ```ini
    DB_HOST=localhost
    DB_USER=your_username
    DB_PASSWORD=your_password
    DB_NAME=data_governor
    ```

### 2. Installation
1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### 3. Running the Application
1.  Start the Flask server:
    ```bash
    python app.py
    ```
    *Note: The application will automatically create necessary database tables on the first run.*

2.  Open your browser and navigate to:
    ```
    http://localhost:5000
    ```

## Features
- **Secure Auth**: Sign up with `@adventz.com` email. Login generates a JWT token.
- **Data Persistence**:
    -   **Projects**: Import Excel files, and they are saved to MySQL.
    -   **Settings**: Organization details are persisted per user.
- **Dashboard**: Full command center functionality with real-time API integration.

## Project Structure
- `app.py`: Entry point.
- `config.py`: Configuration & Env vars.
- `models/`: Database models (`User`, `Project`, `Settings`).
- `routes/`: API endpoints (`auth`, `dashboard`).
- `services/`: Business logic.
- `templates/`: HTML templates (`index.html`).
- `static/`: Static assets (`logo.png`).
