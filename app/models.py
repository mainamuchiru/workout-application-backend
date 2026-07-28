from sqlalchemy.orm import validates

from .extension import db  # adjust to match your project's actual db import


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50))
    equipment_needed = db.Column(db.Boolean, default=False, nullable=False)

    @validates("name")
    def validate_name(self, key, value):
        if not value or not value.strip():
            raise ValueError("Exercise name cannot be empty.")
        return value

    def __repr__(self):
        return f"<Exercise {self.id} {self.name}>"


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer)
    notes = db.Column(db.Text)

    workout_exercises = db.relationship(
        "WorkoutExercises",
        backref="workout",
        cascade="all, delete-orphan",
        lazy=True,
    )

    __table_args__ = (
        db.CheckConstraint(
            "duration_minutes >= 0", name="ck_workouts_duration_non_negative"
        ),
    )

    @validates("duration_minutes")
    def validate_duration_minutes(self, key, value):
        if value is not None and value < 0:
            raise ValueError("duration_minutes cannot be negative.")
        return value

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

    __table_args__ = (
        db.CheckConstraint("reps >= 0", name="ck_workout_exercises_reps_non_negative"),
        db.CheckConstraint("sets >= 0", name="ck_workout_exercises_sets_non_negative"),
        db.CheckConstraint(
            "duration_seconds >= 0", name="ck_workout_exercises_duration_non_negative"
        ),
    )

    @validates("reps", "sets")
    def validate_non_negative(self, key, value):
        if value is not None and value < 0:
            raise ValueError(f"{key} cannot be negative.")
        return value

    def __repr__(self):
        return f"<WorkoutExercises {self.id} workout={self.workout_id} exercise={self.exercise_id}>"