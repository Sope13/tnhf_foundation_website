# Implementation Plan: The New Hope Foundation

This document outlines the step-by-step process and architectural plan for developing the full-stack web application for the NGO **The New Hope Foundation**.

## Tech Stack Overview
*   **Frontend**: React (JSX), Vanilla CSS, HTML, JavaScript.
*   **Backend**: Django (Python) using Django REST Framework (DRF) to serve APIs.
*   **Database**: MySQL (hosted via XAMPP).

## Role-Based Architecture
The system supports three distinct user roles:
1.  **Viewers**: Public users who can view approved content on the site and submit messages via the Contact Us page (which sends an email).
2.  **Team Members**: Authenticated users who must first register and wait for super-admin approval. Once approved, they can submit content (blogs, events, gallery media). Their submissions go into a "Pending" stage until approved by a super-admin.
3.  **Super-Admin**: The root user(s) with full access to an admin dashboard. They can approve/reject team member registrations, manage all content, and approve/reject content submitted by team members.

---

## Step 1: Environment Setup & Database Initialization

1.  **Install Prerequisites**: 
    *   Node.js (for React frontend)
    *   Python (for Django backend)
    *   XAMPP (for MySQL database)
2.  **Database Creation**:
    *   Start Apache and MySQL from the XAMPP Control Panel.
    *   Open phpMyAdmin (usually `localhost/phpmyadmin`) and create a database named `new_hope_db`.

---

## Step 2: Backend Development (Django)

1.  **Project Initialization**:
    *   Create a virtual environment: `python -m venv venv`
    *   Install Django and DRF: `pip install django djangorestframework mysqlclient djangorestframework-simplejwt django-cors-headers`
    *   Initialize project: `django-admin startproject backend`
    *   Initialize apps: `python manage.py startapp api` and `python manage.py startapp users`
2.  **Configure Database**:
    *   Update `settings.py` to use the MySQL database `new_hope_db`.
3.  **Authentication & Users (`users` app)**:
    *   Create a custom User model inheriting from `AbstractUser` to support roles (e.g., `is_team_member`, `is_superadmin`).
    *   Create models for Team Registration Requests to handle the approval flow.
    *   Configure JWT (JSON Web Tokens) for secure, stateless authentication.
4.  **Content Models (`api` app)**:
    *   **Blogs**: `title`, `content`, `author`, `status` (pending/approved), `created_at`.
    *   **Events**: `name`, `description`, `date`, `location`, `status`.
    *   **Gallery**: `image/video_file`, `caption`, `status`.
    *   **Contact Messages**: `name`, `email`, `message`, `timestamp`.
5.  **API Endpoints & Permissions**:
    *   Set up Django Rest Framework API views.
    *   Apply Role-based permissions:
        *   `GET` requests on active content: Public (Viewers).
        *   `POST`/`PUT`/`DELETE` for Team Members: Can create but defaults to `status="pending"`. Can edit/delete their *own* pending content.
        *   `POST`/`PUT`/`DELETE`/`PATCH` for Super-Admin: Can do everything, plus a special endpoint to change the `status` of content and users to "approved".
6.  **Email Integration**: Configure Django's `send_mail` utility for the Contact Us form to forward messages to the super-admin email.

---

## Step 3: Frontend Development (React)

1.  **Project Initialization**:
    *   Use Vite for a fast React setup: `npx create-vite@latest frontend --template react`
    *   Install Axios (for API calls) and React Router (for page navigation).
2.  **Architecture & Styling**:
    *   Establish a global `index.css` or `App.css` for vanilla CSS adhering to high-quality, modern, and dynamic aesthetics (e.g., glassmorphism, responsive grids, hover animations).
    *   Create reusable cohesive UI components (Buttons, Navbars, Footers, Modals).
3.  **Routing Setup**:
    *   **Public Routes**: `/` (Home), `/about` (About Us), `/events` (Events), `/gallery` (Gallery), `/blogs` (Blogs), `/contact` (Contact Us), `/login`, `/register`.
    *   **Protected Routes (Team Member)**: `/team/dashboard` (Submit content, view status of submissions).
    *   **Admin Routes (Super-Admin)**: `/admin/dashboard` (Manage team roles, approve content, manage all site entities).
4.  **State Management**:
    *   Use standard React Context to manage Authorization state globally (saving JWT tokens in local storage or HTTP-only cookies).
5.  **Page Implementation Details**:
    *   Integrate API endpoints into each respective page.
    *   Implement secure PrivateRoute wrappers in React Router so unauthorized users are blocked from dashboard paths.

---

## Step 4: Integration & Workflow Testing

1.  **CORS & Networking**:
    *   Ensure Django is configured via `django-cors-headers` to accept requests from the React frontend port (usually `localhost:5173`).
2.  **Workflow Validation**:
    *   Register as a new Team Member -> Check if Super-admin sees request -> Approve -> Login as Team Member.
    *   Create a Blog Post as Team Member -> Ensure it does NOT show up on `/blogs` for viewers -> Approve as Super-admin -> Ensure it DOES show up.
    *   Test Viewer Contact Form -> Verify email is sent via backend.

---

## Open Questions for You

> [!CAUTION]
> Before we proceed to create the project files, please review the plan and let me know:
> 1. In the next phase, which part would you like me to focus on first? Setting up the Django Database & APIs, or the React project structure?
> 2. Are there any specific vanilla CSS themes or color palettes you have in mind for "The New Hope Foundation"?

---
