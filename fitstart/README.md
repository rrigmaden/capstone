# FitStart — Beginner Workout Generator and Progress Tracker

## Project Overview

FitStart is a beginner-friendly fitness web application designed to help people who are new to the gym get started with exercise. The application generates workout routines and allows users to track their completed workouts and total exercise minutes for the week.

The goal of FitStart is to make starting a fitness journey simple, accessible, and encouraging.

## Features

- **Workout Generator:** Generate beginner-friendly routines for full-body, upper-body, lower-body, and cardio workouts.
- **Exercise Instructions:** View exercises along with suggested sets and repetitions or duration.
- **Weekly Progress Tracker:** Record completed workouts and their duration.
- **Progress Summary:** View the number of workouts completed and total minutes exercised during the current week.
- **Navigation:** Move between the home page, workout generator, and progress tracker.
- **Responsive Design:** Uses Bootstrap 5 to help the application display on different screen sizes.

## Technologies Used

- Python
- Flask
- HTML and Jinja templates
- Bootstrap 5
- Gunicorn
- Visual Studio Code

## Project Structure

```text
fitstart/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    ├── base.html
    ├── index.html
    ├── workouts.html
    └── progress.html
```

## Installation and Setup

1. Clone or download the project.
2. Open the project folder in Visual Studio Code.
3. Create and activate a Python virtual environment.

On macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

4. Install the required packages:

```bash
python3 -m pip install -r requirements.txt
```

5. Start the Flask application:

```bash
python3 app.py
```

6. Open the application in a web browser:

```text
http://127.0.0.1:5000
```

## How to Use FitStart

1. Open the home page.
2. Navigate to the Workout Generator.
3. Select a workout category and generate a routine.
4. Complete the workout at a comfortable pace.
5. Navigate to Weekly Progress.
6. Enter the workout type and duration, then save the workout.
7. Review your weekly workout count and total exercise minutes.

## Data Storage

FitStart uses a Python list to store completed workout records. It does not require a database. Currently, workout records are stored in memory and are lost when the Flask application restarts.

## AI Assistance and Prompts

AI assistance was used to help plan, generate, explain, and troubleshoot parts of the application. The following prompts document the AI-assisted development process.

### Original Application Generation Prompt

> I am a beginner learning Python and Flask. Build a small Flask app:
>
> Build a workout app that generates different workouts and tracks your progress for the week. Aimed for beginner gym goers.
>
> Requirements:
> - app.py with app = Flask(__name__) and one route per page
> - templates/base.html with a main navigation bar linking every page and a footer; every other page extends it with {% block content %}
> - at least 3 HTML pages: index.html plus at least two more
> - at least one HTML form that the app processes and responds to
> - Bootstrap 5 from a CDN for styling, no other frameworks
> - no database: keep data in a Python list or read it from a JSON file
> - requirements.txt containing Flask and gunicorn
> - end app.py with: if __name__ == "__main__": app.run(debug=True)
>
> Show every file with its full path, and explain each file in one or two sentences.

### Follow-Up Prompts Used During Development

**Project folder structure**
- "Are these all files within the fitstart folder or are some also folders?"

**Troubleshooting Flask**
- "Is it because I just ran without finishing in Run Without Debugging?"
- "How to find other terminals?"
- "Address already in use. Port 5000 is in use by another program."
- "What should I do when I get [Errno 2] No such file or directory?"

**Documentation**
- "What is OpenAPI? I need to put the app and generated AI prompts into README."

These prompts reflect the process of generating the initial application, understanding its folder structure, troubleshooting the local development environment, and documenting AI assistance.

## Future Improvements

- Save workout records to a JSON file so progress persists after restarting the application.
- Add workout goals, such as completing three sessions per week.
- Allow users to customize exercises and workout duration.
- Add progress charts and a longer-term workout history.
- Provide additional beginner-friendly workout variations.

## Conclusion

FitStart demonstrates how Python and Flask can be used to build a simple interactive web application. It combines HTML templates, form processing, Python data structures, and Bootstrap styling to help beginner gym-goers generate workouts and monitor their weekly activity.
