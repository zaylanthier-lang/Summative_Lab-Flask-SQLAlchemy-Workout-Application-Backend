import sys
import os
import pytest

# Allows pytest to find files inside server/
sys.path.append(os.path.abspath("server"))

from app import app
from models import db, Workout, Exercise, WorkoutExercise


@pytest.fixture
def client():

    # Configure app for testing
    app.config["TESTING"] = True

    # Use temporary in-memory database
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.app_context():

        # Create tables
        db.create_all()

        # Create sample exercise
        exercise = Exercise(
            name="Push Ups",
            category="Strength",
            equipment_needed=False
        )

        # Create sample workout
        workout = Workout(
            date="2026-05-23",
            duration_minutes=45,
            notes="Upper body workout"
        )

        # Add to database
        db.session.add_all([
            exercise,
            workout
        ])

        db.session.commit()

        # Flask test client
        yield app.test_client()

        # Cleanup database after tests
        db.session.remove()
        db.drop_all()


# =========================
# HOME ROUTE TEST
# =========================

def test_home_route(client):

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Workout API Backend"


# =========================
# WORKOUT ROUTES
# =========================

def test_get_workouts(client):

    response = client.get("/workouts")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_single_workout(client):

    response = client.get("/workouts/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == 1
    assert data["duration_minutes"] == 45


def test_create_workout(client):

    response = client.post(
        "/workouts",
        json={
            "date": "2026-05-24",
            "duration_minutes": 30,
            "notes": "Leg day"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["duration_minutes"] == 30
    assert data["notes"] == "Leg day"


def test_delete_workout(client):

    response = client.delete("/workouts/1")

    assert response.status_code == 204


# =========================
# EXERCISE ROUTES
# =========================

def test_get_exercises(client):

    response = client.get("/exercises")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_single_exercise(client):

    response = client.get("/exercises/1")

    assert response.status_code == 200

    data = response.get_json()

    assert data["id"] == 1
    assert data["name"] == "Push Ups"


def test_create_exercise(client):

    response = client.post(
        "/exercises",
        json={
            "name": "Squats",
            "category": "Legs",
            "equipment_needed": False
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["name"] == "Squats"


def test_delete_exercise(client):

    response = client.delete("/exercises/1")

    assert response.status_code == 204


# =========================
# JOIN TABLE TEST
# =========================

def test_add_exercise_to_workout(client):

    response = client.post(
        "/workouts/1/exercises/1/workout_exercises",
        json={
            "reps": 15,
            "sets": 4,
            "duration_seconds": 60
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["workout_id"] == 1
    assert data["exercise_id"] == 1
    assert data["reps"] == 15
    assert data["sets"] == 4