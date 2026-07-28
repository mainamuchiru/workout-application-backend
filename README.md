# Workout Application Backend

## Project Description

The Workout Application Backend is a RESTful API built with **Python** and **Flask**. It provides backend services for a workout tracking application, allowing users to create and manage workouts, exercises, and the relationship between them. The project uses **SQLAlchemy** as the ORM, **Marshmallow** for serialization and validation, and **Flask-Migrate** for database migrations.

---

## Technologies Used

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Marshmallow
* SQLite

---

# Installation Instructions

### 1. Clone the repository

```bash
git clone https://github.com/mainamuchiru/workout-application-backend.git
cd workout-application-backend
```

> **Important:** Run all commands from the project root (`workout-application-backend`). Do **not** change into the `app` directory.

---

### 2. Remove the existing virtual environment (if present)

If a `venv` folder exists after cloning the repository, delete it before creating a new one. Virtual environments are machine-specific and should not be shared between computers.

#### Windows

```bash
rmdir /s /q venv
```

#### macOS/Linux

```bash
rm -rf venv
```

---

### 3. Create and activate a virtual environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

> **Ubuntu/Debian users:** If you receive an `ensurepip is not available` error while creating the virtual environment, install the required package first:

```bash
sudo apt update
sudo apt install python3-venv
```

If you're using a specific Python version (for example, Python 3.12):

```bash
sudo apt install python3.12-venv
```

---

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 5. Initialize the database

Before running any Flask commands, confirm you're in the project root. You should see something similar to:

```text
app/
migrations/
instance/
requirements.txt
README.md
run.py
```

If you accidentally navigated into the `app` directory:

```bash
cd ..
```

Apply the database migrations:

cd .. into app folder

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

---

### 6. Seed the database

Populate the database with sample workout and exercise data.

```bash
python -m app.seed
```

---

# Running the Application

Start the Flask development server:

```bash
python run.py
```

The API will be available at:

```
http://127.0.0.1:5555
```

---

# API Endpoints

> Ensure the server is running before testing the endpoints.

---

## Workouts

### GET `/workouts`

Returns all workouts.

```bash
curl http://127.0.0.1:5555/workouts
```

---

### POST `/workouts`

Creates a new workout.

```bash
curl -X POST http://127.0.0.1:5555/workouts \
-H "Content-Type: application/json" \
-d '{
  "date": "2025-08-01",
  "duration": 60,
  "notes": "Upper body workout"
}'
```

---

### GET `/workouts/<id>`

Returns a workout by its ID.

```bash
curl http://127.0.0.1:5555/workouts/1
```

---

### DELETE `/workouts/<id>`

Deletes a workout.

```bash
curl -X DELETE http://127.0.0.1:5555/workouts/1
```

---

## Exercises

### GET `/exercises`

Returns all exercises.

```bash
curl http://127.0.0.1:5555/exercises
```

---

### POST `/exercises`

Creates a new exercise.

```bash
curl -X POST http://127.0.0.1:5555/exercises \
-H "Content-Type: application/json" \
-d '{
  "name": "Push Ups",
  "category": "Strength",
  "equipment_required": false
}'
```

---

### GET `/exercises/<id>`

Returns an exercise by its ID.

```bash
curl http://127.0.0.1:5555/exercises/1
```

---

### DELETE `/exercises/<id>`

Deletes an exercise.

```bash
curl -X DELETE http://127.0.0.1:5555/exercises/1
```

---

## Workout Exercises

### POST `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises`

Associates an exercise with a workout while storing workout-specific information.

```bash
curl -X POST \
http://127.0.0.1:5555/workouts/1/exercises/2/workout_exercises \
-H "Content-Type: application/json" \
-d '{
  "repetitions": 12,
  "sets": 3,
  "duration": 60
}'
```

The request stores:

* Repetitions
* Sets
* Duration (seconds)

---

# Database Models

### Workout

Stores workout information including:

* Date
* Duration
* Notes

### Exercise

Stores exercise information including:

* Name
* Category
* Equipment Required

### WorkoutExercises

A join table connecting workouts and exercises while storing:

* Repetitions
* Sets
* Duration

---

# Features

* Create workouts
* Retrieve workouts
* Delete workouts
* Create exercises
* Retrieve exercises
* Delete exercises
* Associate exercises with workouts
* Store workout-specific exercise details
* Database migrations with Flask-Migrate
* Input validation using Marshmallow and SQLAlchemy
* Seed the database with sample data

---

# Author

**Philip Muchiru**
