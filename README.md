# The New Hope Foundation

A local development guide for the The New Hope Foundation project.

This repository has two major parts:

- `frontend/`: React app built with Vite
- `backend/`: Django REST API with JWT authentication and MySQL

The React app sends API requests to the Django backend at `http://localhost:8000`.

---

## 1. What you need first

Recommended tools before you start:

- Node.js and npm
- Python 3.11 or 3.12
- MySQL server
- A terminal or PowerShell window

If you need a clean install path, use the official installers for Node and Python, then install MySQL locally.

---

## 2. Frontend setup

The frontend is the first place to prepare because it is the user-facing app.

### 2.1 Go to the frontend folder

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\frontend"
```

### 2.2 Install dependencies

```powershell
npm install
```

This command downloads the packages that the React app needs, including:

- `react`
- `react-dom`
- `react-router-dom`
- `axios`
- `lucide-react`
- `react-icons`
- `react-quill-new`
- `react-easy-crop`
- `vite`

### 2.3 Run the frontend locally

```powershell
npm run dev
```

After this command, Vite will start the app and show a local address such as:

- `http://localhost:5173`

Open this URL in your browser to see the user interface.

> The frontend expects the backend API to be available at `http://localhost:8000`.

---

## 3. Backend setup

The backend is built using Django REST Framework with JWT authorization.

### 3.1 Go to the backend folder

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\backend"
```

### 3.2 Create a Python virtual environment

```powershell
python -m venv .venv
```

This isolates the backend dependencies so they do not affect other Python projects on your machine.

### 3.3 Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks the script, allow it temporarily:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3.4 Install Django and API dependencies

```powershell
pip install django==5.2.13 djangorestframework djangorestframework-simplejwt django-cors-headers mysqlclient
```

These packages provide the project with:

- Django core functionality
- REST API support
- JWT login and token refresh
- Cross-origin requests from the frontend
- MySQL database connectivity

---

## 4. Database setup

This project uses MySQL with the following default settings from `backend/new_hope_core/settings.py`:

- `NAME`: `new_hope_db`
- `USER`: `root`
- `PASSWORD`: `` (empty)
- `HOST`: `localhost`
- `PORT`: `3306`

### 4.1 Create the MySQL database

Open MySQL and run:

```sql
CREATE DATABASE new_hope_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

If your MySQL root account has a password, update `backend/new_hope_core/settings.py` before running the backend.

### 4.2 Apply Django migrations

From the backend folder with the virtual environment active:

```powershell
python manage.py makemigrations
python manage.py migrate
```

This creates all required tables for users, blogs, events, gallery items, sponsorships, carousel items, and contact records.

### 4.3 Create a superuser

```powershell
python manage.py createsuperuser
```

Use this account to log into Django admin if you want to inspect or edit data directly.

---

## 5. Run the backend

Start the Django server:

```powershell
python manage.py runserver
```

The backend should now be available at:

- `http://127.0.0.1:8000`

The frontend will call API routes under `/api/`, for example:

- `http://localhost:8000/api/blogs/`
- `http://localhost:8000/api/events/`
- `http://localhost:8000/api/users/login/`

---

## 6. Bring both parts together

Use two terminal windows at the same time:

1. Backend terminal: run Django with `python manage.py runserver`
2. Frontend terminal: run Vite with `npm run dev`

Then open:

- `http://localhost:5173`

The frontend will display content by fetching it from the backend.

---

## 7. Project structure overview

```
The_New_Hope_Foundation/
├─ frontend/        # React/Vite app
│  ├─ package.json
│  ├─ src/
│  │  ├─ pages/
│  │  ├─ components/
│  │  └─ context/
│  └─ vite.config.js
└─ backend/         # Django REST API
   ├─ manage.py
   ├─ new_hope_core/
   ├─ api/
   └─ users/
```

### Where key functionality lives

- React page routing and UI: `frontend/src/pages/`
- Authentication context: `frontend/src/context/AuthContext.jsx`
- API routes and serializers: `backend/api/`
- Custom user model and auth endpoints: `backend/users/`
- Database settings: `backend/new_hope_core/settings.py`

---

## 8. Useful notes

- `CORS_ALLOW_ALL_ORIGINS = True` is already enabled for development.
- If you want a more secure production setup later, lock down allowed origins and move database credentials into environment variables.
- If MySQL is difficult on Windows, you can install MariaDB or use a compatible wheel for `mysqlclient`.

---

## 9. Quick start summary

1. Install Node + npm
2. Install Python
3. Install MySQL
4. `cd frontend && npm install`
5. `cd backend && python -m venv .venv`
6. `.
venv\Scripts\Activate.ps1`
7. `pip install django==5.2.13 djangorestframework djangorestframework-simplejwt django-cors-headers mysqlclient`
8. `python manage.py migrate`
9. `python manage.py createsuperuser`
10. `python manage.py runserver`
11. `npm run dev`
12. Open `http://localhost:5173`

---

## 10. If you want screenshots

The setup is simple enough that screenshots are optional, but the stages would be:

- installing dependencies in `frontend/`
- activating the Python virtualenv in `backend/`
- running `python manage.py runserver`
- opening `http://localhost:5173`

If you want, I can also add a second file with commands and sample output for each step.
