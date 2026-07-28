from datetime import date
from .app import app          # ← import the Flask instance, not the module
from .models import db, Exercise, Workout, WorkoutExercises

with app.app_context():
    # start fresh
    WorkoutExercises.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    squats = Exercise(name="Squats", category="Legs", equipment_needed=False)
    plank = Exercise(name="Plank", category="Core", equipment_needed=False)
    bench_press = Exercise(name="Bench Press", category="Chest", equipment_needed=True)

    db.session.add_all([squats, plank, bench_press])
    db.session.commit()

    workout1 = Workout(date=date(2026, 7, 20), duration_minutes=45, notes="Leg day")
    workout2 = Workout(date=date(2026, 7, 22), duration_minutes=30, notes="Core + upper body")

    db.session.add_all([workout1, workout2])
    db.session.commit()

    workout_exercises = [
        WorkoutExercises(workout_id=workout1.id, exercise_id=squats.id, reps=12, sets=4),
        WorkoutExercises(workout_id=workout2.id, exercise_id=plank.id, duration_seconds=60),
        WorkoutExercises(workout_id=workout2.id, exercise_id=bench_press.id, reps=10, sets=3),
    ]

    db.session.add_all(workout_exercises)
    db.session.commit()

    print("Seeded database!")