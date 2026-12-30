# Walkthrough: The New Hope Foundation

We have successfully developed the full-stack web application for **The New Hope Foundation**. The site is modern, secure, and ready to serve your community.

## 🚀 What has been built

### 🎨 Visual & Public Experience
- **Premium Design**: A unique "Refreshing & Professional" aesthetic using the navy, mustard, and beige palette.
- **Dynamic Home Page**: Featuring a custom carousel (using your real images), activities overview, events highlights, and latest news.
- **Fully Integrated Pages**:
    - **Events**: Filterable events by Past, Ongoing, and Future. Includes a Push Notification subscription button.
    - **Gallery**: A clean grid for photos and videos.
    - **Blogs**: A categorized news feed for stories and posters.
    - **Contact & Sponsor**: Two distinct forms that capture user data and store it securely for the admin.

### 🔐 Security & Roles
- **Join Us System**: A protected registration flow. Team Members must enter the secret code (`NEWHOPE2026`) to register.
- **JWT Authentication**: Secure, industrial-standard login system that keeps unauthorized users away from private areas.
- **Role-Based Access**:
    - **Viewers**: See only approved, public content.
    - **Team Members**: Access a **Workstation** to draft content with a real-time "Live Preview".
    - **Super-Admin**: Access a **Command Center** to moderate all content and users.

### ⚙️ The Engine (Backend)
- **Django REST Framework**: A powerful API serving all components.
- **MySQL Database**: Hosted through your XAMPP server for robust data storage.
- **Moderation Workflow**: Every piece of content (Blogs, Events, Photos) uploaded by a team member is hidden from the public until the Super-Admin clicks "Approve" in the dashboard.

## 🛠️ Testing Your New Website

To see the site in action locally, follow these steps:

1. **Start the Backend**:
   - Ensure XAMPP (Apache & MySQL) is running.
   - In terminal: `cd backend; python manage.py runserver`
2. **Start the Frontend**:
   - In a second terminal: `cd frontend; npm run dev`
3. **Visit the Site**:
   - Open your browser to the URL shown by Vite (usually `localhost:5173`).

---

## 🛠️ Troubleshooting & Compatibility Notes

During the final setup, several fixes were applied to ensure the application runs smoothly on your environment:

### 🧩 Fixed "Blank Page" Issue
The blank page was caused by a missing import in `Home.jsx`. This has been fixed, and the frontend should now render correctly.

### 💾 Database Compatibility (MariaDB)
Your environment uses **MariaDB 10.4**. 
- Recent versions of Django (5.0+) require MariaDB 10.5 or later.
- We have **downgraded Django to 4.2 LTS** to ensure full compatibility with your current database setup. 
- Please **do not update Django** unless you also upgrade your MariaDB version.

### 📦 Missing Dependencies
We have installed the following required packages that were missing:
- `djangorestframework-simplejwt`: Required for the login and dashboard functionality.

---

> [!TIP]
> **Pro-Tip**: You can now go to `localhost:8000/admin` to log in with a Super-Admin account and start approving users and content directly!

> [!IMPORTANT]
> **Image Assets**: Don't forget to place your high-res photos in `frontend/public/assets/` named as `hero1.jpg`, `hero2.jpg`, etc., to see your custom carousel come to life.

This project is now fully configured for your local environment. Congratulations on your new foundation website!
