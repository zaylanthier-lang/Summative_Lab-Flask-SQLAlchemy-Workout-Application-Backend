#!/usr/bin/env python3

from app import app
from models import *

with app.app_context():

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    pushups = Exercise(
        name='Push Ups',
        category='Strength',
        equipment_needed=False
    )

    squats = Exercise(
        name='Squats',
        category='Legs',
        equipment_needed=False
    )

    workout1 = Workout(
        date='2026-05-23',
        duration_minutes=45,
        notes='Upper body workout'
    )

    db.session.add_all([
        pushups,
        squats,
        workout1
    ])

    db.session.commit()

    workout_exercise = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=pushups.id,
        reps=15,
        sets=4,
        duration_seconds=60
    )

    db.session.add(workout_exercise)

    db.session.commit()

    print("Seeded database!")