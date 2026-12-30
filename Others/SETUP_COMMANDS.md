# Setup commands and example output

This file shows each setup step with the exact commands to run and sample output you should see.

---

## 1. Frontend setup

### 1.1 Go to the frontend folder

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\frontend"
```

### 1.2 Install dependencies

```powershell
npm install
```

Sample output:

```text
added 204 packages, and audited 205 packages in 7s

12 packages are looking for funding
  run `npm fund` for details

found 0 vulnerabilities
```

### 1.3 Start Vite

```powershell
npm run dev
```

Sample output:

```text
VITE v4.5.0  ready in 450 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

At this point, the browser should open or you can paste `http://localhost:5173` into your browser.

---

## 2. Backend setup

### 2.1 Go to the backend folder

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\backend"
```

### 2.2 Create a virtual environment

```powershell
python -m venv .venv
```

Sample output:

```text
# usually no output if successful
```

### 2.3 Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

Sample output:

```text
(.venv) PS C:\Users\HP\Desktop\The_New_Hope_Foundation\backend>
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

---

## 3. Install backend packages

```powershell
pip install django==5.2.13 djangorestframework djangorestframework-simplejwt django-cors-headers mysqlclient
```

Sample output:

```text
Collecting django==5.2.13
  Downloading Django-5.2.13-py3-none-any.whl (8.1 MB)
Collecting djangorestframework
  Downloading djangorestframework-4.0.0-py3-none-any.whl (?? kB)
Collecting djangorestframework-simplejwt
  Downloading djangorestframework_simplejwt-2.0.0-py3-none-any.whl (?? kB)
Collecting django-cors-headers
  Downloading django_cors_headers-4.0.0-py3-none-any.whl (?? kB)
Collecting mysqlclient
  Downloading mysqlclient-2.2.0-cp311-cp311-win_amd64.whl (?? kB)
Installing collected packages: ...
Successfully installed Django-5.2.13 djangorestframework-4.0.0 djangorestframework-simplejwt-2.0.0 django-cors-headers-4.0.0 mysqlclient-2.2.0
```

If `mysqlclient` fails on Windows, consider using an appropriate wheel or install MariaDB client tools before retrying.

---

## 4. Database setup

### 4.1 Create the MySQL database

Use your MySQL shell, Workbench, or command line.

Example SQL:

```sql
CREATE DATABASE new_hope_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Sample output from MySQL shell:

```text
Query OK, 1 row affected (0.00 sec)
```

### 4.2 Run Django migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

Sample output:

```text
Migrations for 'users':
  backend\users\migrations\0001_initial.py
    - Create model CustomUser

Applying contenttypes.0001_initial... OK
Applying auth.0001_initial... OK
Applying users.0001_initial... OK
Applying api.0001_initial... OK
...
```

### 4.3 Create a superuser

```powershell
python manage.py createsuperuser
```

Sample interactive output:

```text
Username (leave blank to use 'hp'): admin
Email address: admin@example.com
Password:
Password (again):
Superuser created successfully.
```

---

## 5. Run the backend

```powershell
python manage.py runserver
```

Sample output:

```text
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).
May 03, 2026 - 12:05:00
Django version 5.2.13, using settings 'new_hope_core.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

At this point the backend is running and ready to accept requests from the frontend.

---

## 6. Final run sequence

Open two terminal windows.

1. Backend terminal:

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\backend"
.venv\Scripts\Activate.ps1
python manage.py runserver
```

2. Frontend terminal:

```powershell
cd "C:\Users\HP\Desktop\The_New_Hope_Foundation\frontend"
npm run dev
```

Then open:

```text
http://localhost:5173
```

The frontend should now load and display content fetched from the backend.

---

## 7. Troubleshooting notes

- If the frontend cannot reach the backend, confirm Django is running at `http://127.0.0.1:8000`.
- If MySQL is not connecting, verify the database name, user, password, host, and port in `backend/new_hope_core/settings.py`.
- For CORS issues, note that the project already allows all origins during development.
