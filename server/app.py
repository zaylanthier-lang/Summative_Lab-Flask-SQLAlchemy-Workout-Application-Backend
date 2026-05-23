#!/usr/bin/env python3

#!/usr/bin/env python3

from flask import Flask, request, jsonify, make_response
from flask_migrate import Migrate

from models import db, Workout, Exercise, WorkoutExercise

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)


@app.route('/')
def home():
    return make_response(
        jsonify({"message": "Workout API Backend"}),
        200
    )


@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()

    return make_response(jsonify([
        {
            "id": workout.id,
            "date": workout.date,
            "duration_minutes": workout.duration_minutes,
            "notes": workout.notes
        }
        for workout in workouts
    ]), 200)


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    return make_response(jsonify({
        "id": workout.id,
        "date": workout.date,
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes
    }), 200)


@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    workout = Workout(
        date=data.get('date'),
        duration_minutes=data.get('duration_minutes'),
        notes=data.get('notes')
    )

    db.session.add(workout)
    db.session.commit()

    return make_response(jsonify({
        "id": workout.id,
        "date": workout.date,
        "duration_minutes": workout.duration_minutes,
        "notes": workout.notes
    }), 201)


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)

    if not workout:
        return make_response(jsonify({"error": "Workout not found"}), 404)

    db.session.delete(workout)
    db.session.commit()

    return make_response('', 204)


@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()

    return make_response(jsonify([
        {
            "id": exercise.id,
            "name": exercise.name,
            "category": exercise.category,
            "equipment_needed": exercise.equipment_needed
        }
        for exercise in exercises
    ]), 200)


@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    return make_response(jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed
    }), 200)


@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    exercise = Exercise(
        name=data.get('name'),
        category=data.get('category'),
        equipment_needed=data.get('equipment_needed')
    )

    db.session.add(exercise)
    db.session.commit()

    return make_response(jsonify({
        "id": exercise.id,
        "name": exercise.name,
        "category": exercise.category,
        "equipment_needed": exercise.equipment_needed
    }), 201)


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)

    if not exercise:
        return make_response(jsonify({"error": "Exercise not found"}), 404)

    db.session.delete(exercise)
    db.session.commit()

    return make_response('', 204)


@app.route(
    '/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises',
    methods=['POST']
)
def add_exercise_to_workout(workout_id, exercise_id):
    data = request.get_json()

    workout_exercise = WorkoutExercise(
        workout_id=workout_id,
        exercise_id=exercise_id,
        reps=data.get('reps'),
        sets=data.get('sets'),
        duration_seconds=data.get('duration_seconds')
    )

    db.session.add(workout_exercise)
    db.session.commit()

    return make_response(jsonify({
        "id": workout_exercise.id,
        "workout_id": workout_exercise.workout_id,
        "exercise_id": workout_exercise.exercise_id,
        "reps": workout_exercise.reps,
        "sets": workout_exercise.sets,
        "duration_seconds": workout_exercise.duration_seconds
    }), 201)


if __name__ == '__main__':
    app.run(port=5555, debug=True)