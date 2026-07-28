from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
db = SQLAlchemy()

# Define Models here

from app import db  


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50))
    equipment_needed = db.Column(db.Boolean, default=False, nullable=False)

    def __repr__(self):
        return f"<Exercise {self.id} {self.name}>"


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer)
    notes = db.Column(db.Text)

    # deleting a Workout removes its join-table rows too (a workout "owns"
    # its list of performed exercises). We don't cascade from Exercise,
    # since an exercise is a reusable library entry, not something that
    # should vanish (or take workout history with it) if ever removed.
    workout_exercises = db.relationship(
        "WorkoutExercises",
        backref="workout",
        cascade="all, delete-orphan",
        lazy=True,
    )

    def __repr__(self):
        return f"<Workout {self.id} {self.date}>"


class WorkoutExercises(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    exercise = db.relationship("Exercise", backref="workout_exercises", lazy=True)

    def __repr__(self):
        return f"<WorkoutExercises {self.id} workout={self.workout_id} exercise={self.exercise_id}>"