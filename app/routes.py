from datetime import date

from flask import Blueprint, request, jsonify, make_response

from .models import db, Workout, Exercise, WorkoutExercises

api_bp = Blueprint("api", __name__)


# ---------- serialization helpers ----------
# Kept as plain dict-builders rather than marshmallow schemas since none
# were defined for these models yet. Swap these out for schema.dump(...)
# later if you add SQLAlchemyAutoSchema classes for Workout/Exercise.

def exercise_to_dict(exercise):
    return {
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed,
    }


def workout_to_dict(workout):
    return {
        "id": workout.id,
        "date": workout.date.isoformat() if workout.date else None,
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes,
    }


def workout_exercise_to_dict(we):
    return {
        "id": we.id,
        "workout_id": we.workout_id,
        "exercise_id": we.exercise_id,
        "exercise_name": we.exercise.name if we.exercise else None,
        "reps": we.reps,
        "sets": we.sets,
        "duration_seconds": we.duration_seconds,
    }


# ---------- Workout routes ----------

@api_bp.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify([workout_to_dict(w) for w in workouts]), 200


@api_bp.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json(silent=True) or {}

    if "date" not in data:
        return make_response(jsonify({"error": "date is required"}), 400)

    try:
        workout_date = date.fromisoformat(data["date"])
    except ValueError:
        return make_response(
            jsonify({"error": "date must be in YYYY-MM-DD format"}), 400
        )

    workout = Workout(
        date=workout_date,
        duration_minutes=data.get("duration_minutes"),
        notes=data.get("notes"),
    )
    db.session.add(workout)
    db.session.commit()

    return jsonify(workout_to_dict(workout)), 201


@api_bp.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    payload = workout_to_dict(workout)
    # Stretch goal: include reps/sets/duration from WorkoutExercises
    payload["exercises"] = [
        workout_exercise_to_dict(we) for we in workout.workout_exercises
    ]
    return jsonify(payload), 200


@api_bp.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    # Stretch goal (delete associated WorkoutExercises) is handled by the
    # cascade="all, delete-orphan" set on Workout.workout_exercises in the
    # model, as long as the delete goes through the ORM like this.
    db.session.delete(workout)
    db.session.commit()

    return make_response("", 204)


# ---------- Exercise routes ----------

@api_bp.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify([exercise_to_dict(e) for e in exercises]), 200


@api_bp.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json(silent=True) or {}

    if "name" not in data:
        return make_response(jsonify({"error": "name is required"}), 400)

    exercise = Exercise(
        name=data["name"],
        category=data.get("category"),
        equipment_needed=data.get("equipment_needed", False),
    )
    db.session.add(exercise)
    db.session.commit()

    return jsonify(exercise_to_dict(exercise)), 201


@api_bp.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    payload = exercise_to_dict(exercise)
    # associated workouts, de-duplicated (an exercise can appear in a
    # workout more than once via separate WorkoutExercises rows)
    seen_ids = set()
    workouts = []
    for we in exercise.workout_exercises:
        if we.workout and we.workout.id not in seen_ids:
            seen_ids.add(we.workout.id)
            workouts.append(workout_to_dict(we.workout))
    payload["workouts"] = workouts

    return jsonify(payload), 200


@api_bp.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    # Stretch goal: no cascade is set on the Exercise side of the
    # relationship by design (see model notes), so clean up the join
    # rows explicitly here before removing the exercise itself.
    for we in list(exercise.workout_exercises):
        db.session.delete(we)
    db.session.delete(exercise)
    db.session.commit()

    return make_response("", 204)


# ---------- WorkoutExercises route ----------

@api_bp.route(
    "/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises",
    methods=["POST"],
)
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    if workout is None:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    exercise = Exercise.query.get(exercise_id)
    if exercise is None:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    data = request.get_json(silent=True) or {}

    workout_exercise = WorkoutExercises(
        workout_id=workout.id,
        exercise_id=exercise.id,
        reps=data.get("reps"),
        sets=data.get("sets"),
        duration_seconds=data.get("duration_seconds"),
    )
    db.session.add(workout_exercise)
    db.session.commit()

    return jsonify(workout_exercise_to_dict(workout_exercise)), 201