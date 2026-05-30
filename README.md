# Task Management App

A full-stack task management application with FastAPI backend and React frontend.

## Features

- User authentication (Register/Login) with JWT
- Create, Read, Update, Delete tasks
- Mark tasks as complete/incomplete
- SQLite database
- Responsive UI with Tailwind CSS

## Technologies

### Backend
- Python
- FastAPI
- SQLAlchemy
- JWT Authentication
- SQLite

### Frontend
- React
- Vite
- Tailwind CSS
- React Router
- Axios

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- On Windows:
```bash
venv\Scripts\activate
```
- On Mac/Linux:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Start the backend server:
```bash
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:5173`

## API Endpoints

### Authentication
- `POST /register` - Register a new user
- `POST /login` - Login and get JWT token

### Tasks
- `GET /tasks?user_id={id}` - Get all tasks for a user
- `POST /tasks` - Create a new task
- `PUT /tasks/{task_id}` - Update a task
- `DELETE /tasks/{task_id}` - Delete a task

## API Documentation

Once the backend is running, visit `http://localhost:8000/docs` to access the interactive API documentation (Swagger UI).

## Usage

1. Open the application in your browser at `http://localhost:5173`
2. Register a new account
3. Login with your credentials
4. Start managing your tasks:
   - Add new tasks with title and optional description
   - Mark tasks as complete
   - Edit existing tasks
   - Delete tasks

## Project Structure

```
task-app/
├── backend/
│   ├── main.py              # FastAPI application with all endpoints
│   ├── database.py          # Database models and configuration
│   ├── auth.py              # JWT authentication utilities
│   ├── requirements.txt     # Python dependencies
│   └── tasks.db             # SQLite database (created automatically)
└── frontend/
    ├── src/
    │   ├── pages/
    │   │   ├── Login.jsx    # Login page
    │   │   ├── Register.jsx # Register page
    │   │   └── Dashboard.jsx # Task management dashboard
    │   ├── App.jsx          # Main app with routing
    │   └── index.css        # Tailwind CSS directives
    ├── package.json         # Node.js dependencies
    ├── tailwind.config.js   # Tailwind configuration
    └── postcss.config.js    # PostCSS configuration
```
