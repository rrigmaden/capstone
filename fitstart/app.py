from flask import Flask, render_template, request, redirect, url_for
from datetime import date

app = Flask(__name__)

# Beginner-friendly workout options
workout_options = {
    "Full Body": [
        {"name": "Bodyweight Squats", "sets": 2, "reps": "10 reps"},
        {"name": "Wall Push-Ups", "sets": 2, "reps": "8 reps"},
        {"name": "Dumbbell Rows", "sets": 2, "reps": "10 reps per arm"},
        {"name": "Glute Bridges", "sets": 2, "reps": "12 reps"},
        {"name": "Plank", "sets": 2, "reps": "15 seconds"}
    ],
    "Upper Body": [
        {"name": "Incline Bench Press", "sets": 3, "reps": "8 reps"},
        {"name": "Dumbbell Rows", "sets": 2, "reps": "10 reps per arm"},
        {"name": "Dumbbell Shoulder Press", "sets": 2, "reps": "8 reps"},
        {"name": "Bicep Curls", "sets": 2, "reps": "10 reps"}
    ],
    "Lower Body": [
        {"name": "Bodyweight Squats", "sets": 2, "reps": "10 reps"},
        {"name": "Glute Bridges", "sets": 2, "reps": "12 reps"},
        {"name": "Reverse Lunges", "sets": 2, "reps": "8 reps per leg"},
        {"name": "Calf Raises", "sets": 2, "reps": "12 reps"}
    ],
    "Cardio": [
        {"name": "Brisk Walking", "sets": 1, "reps": "10 minutes"},
        {"name": "Marching in Place", "sets": 2, "reps": "1 minute"},
        {"name": "Step-Ups", "sets": 2, "reps": "8 reps per leg"},
        {"name": "Easy Cycling", "sets": 1, "reps": "5 minutes"}
    ]
}

# In-memory progress tracking; no database required.
completed_workouts = []


def get_weekly_workouts():
    today = date.today()
    return [
        workout for workout in completed_workouts
        if workout["week"] == today.isocalendar()[:2]
    ]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/workouts", methods=["GET", "POST"])
def workouts():
    selected_type = "Full Body"
    routine = None

    if request.method == "POST":
        selected_type = request.form.get("workout_type", "Full Body")

        if selected_type not in workout_options:
            selected_type = "Full Body"

        routine = workout_options[selected_type]

    return render_template(
        "workouts.html",
        workout_options=workout_options,
        selected_type=selected_type,
        routine=routine
    )


@app.route("/progress", methods=["GET", "POST"])
def progress():
    if request.method == "POST":
        workout_type = request.form.get("workout_type", "")
        duration = request.form.get("duration", type=int)

        if (
            workout_type in workout_options
            and duration is not None
            and 1 <= duration <= 300
        ):
            today = date.today()

            completed_workouts.append({
                "type": workout_type,
                "duration": duration,
                "date": today.strftime("%b %d, %Y"),
                "week": today.isocalendar()[:2]
            })

            return redirect(url_for("progress"))

    weekly_workouts = get_weekly_workouts()
    total_minutes = sum(
        workout["duration"] for workout in weekly_workouts
    )

    return render_template(
        "progress.html",
        weekly_workouts=weekly_workouts,
        workout_options=workout_options,
        total_workouts=len(weekly_workouts),
        total_minutes=total_minutes
    )


if __name__ == "__main__":
    app.run(debug=True)