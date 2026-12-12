# todolist
Day planning using todo list
# Little Day — Cute Flask To-do App

A simple, classic and cute task manager built with Python Flask, SQLite, HTML, CSS and JavaScript.

## Features
- Add, edit and delete tasks
- Mark tasks as completed
- Filter by active/completed status
- Filter by category
- Set priority and optional due date
- Dashboard counts and completion progress
- Responsive layout for desktop and mobile
- JSON API endpoint at `/api/tasks`

## Tech stack
- Backend: Python, Flask, Flask-SQLAlchemy
- Database: SQLite
- Frontend: HTML, CSS, JavaScript
- Templates: Jinja2

## Run locally

1. Install Python 3.7 or newer (this project uses compatible pinned package versions).
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   Windows:
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:
   ```bash
   python app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

The SQLite database is created automatically on first run.

## API
- `GET /api/tasks` — returns all tasks as JSON.

## Suggested Git workflow
```bash
git init
git add .
git commit -m "Build Little Day task manager"
```

Create an empty GitHub repository named `little-day-todo`, then connect it:

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/little-day-todo.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Project structure
```text
cute_todo_app/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── app.js
```
