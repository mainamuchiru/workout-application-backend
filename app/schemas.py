from marshmallow import fields, validate
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema

from .extension import db
from .models import Exercise, Workout, WorkoutExercises


class ExerciseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Exercise
        load_instance = True
        sqla_session = db.session

    name = fields.String(
        required=True,
        validate=validate.Length(min=1, max=120, error="Name must be 1-120 characters."),
    )
    category = fields.String(
        validate=validate.Length(max=50, error="Category must be 50 characters or fewer.")
    )


class WorkoutSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Workout
        load_instance = True
        sqla_session = db.session

    duration_minutes = fields.Integer(
        validate=validate.Range(min=0, error="Duration cannot be negative.")
    )


class WorkoutExercisesSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = WorkoutExercises
        load_instance = True
        sqla_session = db.session

    reps = fields.Integer(validate=validate.Range(min=0, error="Reps cannot be negative."))
    sets = fields.Integer(validate=validate.Range(min=0, error="Sets cannot be negative."))
    duration_seconds = fields.Integer(
        validate=validate.Range(min=0, error="Duration cannot be negative.")
    )


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExercisesSchema()
workout_exercises_schema = WorkoutExercisesSchema(many=True)