### The New Hope Foundation Website

This repository has two major parts:

- `frontend/`: React app built with Vite
- `backend/`: Django REST API with JWT authentication and MySQL

The React app sends API requests to the Django backend at `http://localhost:8000`.

## Requirements

   Recommended tools before starting:
   
   - Node.js and npm
   - Python 3.11 or 3.12
   - MySQL server
   - A terminal or PowerShell window

### Running the project

   Use two terminal windows at the same time:
   
   1. Backend terminal: run Django with `python manage.py runserver`
   2. Frontend terminal: run Vite with `npm run dev`
   
   Then open:
   
   - `http://localhost:5173`
   
   The frontend will display content by fetching it from the backend.
   

## Project structure overview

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

## Where key functionality lives

   - React page routing and UI: `frontend/src/pages/`
   - Authentication context: `frontend/src/context/AuthContext.jsx`
   - API routes and serializers: `backend/api/`
   - Custom user model and auth endpoints: `backend/users/`
   - Database settings: `backend/new_hope_core/settings.py`
