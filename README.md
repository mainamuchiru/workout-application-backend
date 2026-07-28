# Workout Application Backend

## Description

The Workout Application Backend is a RESTful API built with Python and Flask. It provides the server-side functionality for a workout application by handling requests, managing workout-related data, and interacting with a SQLite database. The project uses SQLAlchemy for database operations, Flask-Migrate for database migrations, and Marshmallow for data serialization and validation.

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── extension.py
│   ├── models.py
│   ├── routes.py
│   ├── schemas.py
│   └── seed.py
├── instance/
│   └── app.db
├── migrations/
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Installation

1. Clone the repository.

```bash
git clone https://github.com/mainamuchiru/workout-application-backend.git
cd workout-application-backend
```

2. Create a virtual environment.

```bash
python -m venv venv
```

3. Activate the virtual environment.

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

4. Install the project dependencies.

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask server with:

```bash
python app/app.py
```

The application will run locally at:

```
http://127.0.0.1:5555
```

## Database

If this is your first time running the project, initialize or update the database using Flask-Migrate before starting the application.

## Author

Created as a Python Flask backend project for a Workout Application.