# College Management System (React + Flask)

A modern full-stack college management website with:
- React frontend (functional components + React Router + Axios)
- Tailwind CSS modern UI (gradient theme, animations, responsive layout)
- Flask REST API backend (modular routes/models/services)
- JWT authentication (register/login)
- SQLite database
- Student module with full CRUD operations

## Folder Structure

```text
college-management-system/
|-- frontend/
|   |-- src/
|   |   |-- api/
|   |   |   `-- client.js
|   |   |-- components/
|   |   |   |-- Footer.jsx
|   |   |   |-- Navbar.jsx
|   |   |   `-- ProtectedRoute.jsx
|   |   |-- context/
|   |   |   `-- AuthContext.jsx
|   |   |-- layouts/
|   |   |   `-- AppLayout.jsx
|   |   |-- pages/
|   |   |   |-- About.jsx
|   |   |   |-- Contact.jsx
|   |   |   |-- Dashboard.jsx
|   |   |   |-- Home.jsx
|   |   |   |-- Login.jsx
|   |   |   |-- Register.jsx
|   |   |   `-- Services.jsx
|   |   |-- App.jsx
|   |   |-- index.css
|   |   `-- main.jsx
|   |-- index.html
|   |-- postcss.config.js
|   |-- tailwind.config.js
|   |-- vite.config.js
|   `-- package.json
|-- backend/
|   |-- app/
|   |   |-- models/
|   |   |   |-- student.py
|   |   |   `-- user.py
|   |   |-- routes/
|   |   |   |-- auth_routes.py
|   |   |   `-- student_routes.py
|   |   |-- services/
|   |   |   |-- auth_service.py
|   |   |   `-- student_service.py
|   |   `-- __init__.py
|   |-- requirements.txt
|   `-- run.py
`-- README.md
```

## Frontend Setup (React + Tailwind)

1. Open terminal in `frontend`:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
2. Frontend runs on Vite dev server (usually `http://localhost:5173`).

## Backend Setup (Flask + SQLite)

1. Open terminal in `backend`:
   ```bash
   cd backend
   python -m venv venv
   ```
2. Activate virtual environment:
   - Windows PowerShell:
     ```bash
     .\venv\Scripts\Activate.ps1
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start Flask server:
   ```bash
   python run.py
   ```
5. Backend runs on `http://127.0.0.1:5000`.

SQLite DB (`college.db`) is auto-created when backend starts.

## API Endpoints

### Auth
- `POST /api/auth/register`
- `POST /api/auth/login`

### Students (JWT required)
- `GET /api/students`
- `POST /api/students`
- `PUT /api/students/<id>`
- `DELETE /api/students/<id>`

## Notes for Submission

- Designed with startup-style gradient visuals and subtle hover/float animations.
- Responsive pages included: Home, About, Services, Contact, Login, Register, Dashboard.
- Contact form and testimonial/feature sections are included on the UI.
- Axios integration handles API requests and auth token injection.
