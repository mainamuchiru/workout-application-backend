# Workout Application Backend

## Project Description

The Workout Application Backend is a RESTful API built with Python and Flask. It provides the backend services for a workout tracking application, allowing users to create and manage workouts, exercises, and the relationship between them. The project uses SQLAlchemy as the ORM, Marshmallow for serialization and validation, and Flask-Migrate for database migrations.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite

## Installation Instructions

### 1. Clone the repository

```bash
git clone https://github.com/mainamuchiru/workout-application-backend.git
cd workout-application-backend
```

### 2. Create and activate a virtual environment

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

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

Run the database migrations:

```bash
flask db upgrade
```

If you need to create migrations after changing models:

```bash
flask db migrate -m "Initial migration"
flask db upgrade
```

### 5. Seed the database

Populate the database with starter data:

```bash
python -m app.seed
```

## Running the Application

Start the Flask development server:

```bash
python app/app.py
```

The API will be available at:

```
http://127.0.0.1:5555
```

---

# API Endpoints

## Workouts

### GET `/workouts`
Returns a list of all workouts.

### POST `/workouts`
Creates a new workout.

### GET `/workouts/<id>`
Returns a specific workout by its ID, including its associated exercises.

### DELETE `/workouts/<id>`
Deletes a workout and its associated workout exercises.

---

## Exercises

### GET `/exercises`
Returns a list of all exercises.

### POST `/exercises`
Creates a new exercise.

### GET `/exercises/<id>`
Returns a specific exercise by its ID, including the workouts it belongs to.

### DELETE `/exercises/<id>`
Deletes an exercise and its associated workout exercise records.

---

## Workout Exercises

### POST `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises`

Associates an exercise with a workout and stores workout-specific information such as:

- Repetitions
- Sets
- Duration (seconds)

---

## Database Models

- **Workout** – Stores workout information such as date, duration, and notes.
- **Exercise** – Stores exercise details including name, category, and equipment requirements.
- **WorkoutExercises** – Join table that connects workouts and exercises while storing exercise-specific workout information (reps, sets, duration).

## Features

- Create, retrieve, and delete workouts
- Create, retrieve, and delete exercises
- Associate exercises with workouts
- Input validation using Marshmallow and SQLAlchemy
- Database migrations with Flask-Migrate
- Seed database with sample workout and exercise data

## Author
Philip Muchiru