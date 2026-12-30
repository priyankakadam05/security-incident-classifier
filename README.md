# Security Incident Classification Tool

A Machine Learning based web application that classifies security incidents into Phishing, Malware and Unauthorized Access.

## 🌐 Live Demo

[Click here to use the live application](https://security-incident-classifier.onrender.com)

## 💻 GitHub Repository

You are viewing the source code of this project.

## 🛠️ Technologies Used

- Python
- Flask
- Scikit-learn
- TF-IDF
- Logistic Regression
- SQLite
- HTML & CSS
- Render


## Architecture
Browser (HTML, CSS, JS, Chart.js) -> Flask (app.py) -> classifier.py (TF-IDF + Logistic Regression, plus keyword rules) -> database.py (SQLite) -> pages rendered from stored records.

## Structure (extracting the ZIP creates it; nothing to paste)
    app.py            routes, validation, CSRF, CSV export
    config.py         settings, recommendations, 15 sample incidents
    classifier.py     prediction, explanation, severity
    train_model.py    training and evaluation
    database.py       SQLite operations
    data/incidents.csv   48 training examples
    models/           model.joblib and metrics.json (created by training)
    templates/        pages        static/   CSS and JavaScript
    incidents.db      created automatically

## Run on Windows (VS Code)
Install Python 3.11+ (tick "Add to PATH"). Open the extracted folder in VS Code, then Terminal > New Terminal:

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python train_model.py
    python app.py

Open http://127.0.0.1:5000. Stop with Ctrl+C.

## Troubleshooting
- `python` not found: use `py`, or reinstall Python with "Add to PATH".
- Activation blocked in PowerShell: `Set-ExecutionPolicy -Scope Process RemoteSigned`, then activate again.
- `ModuleNotFoundError`: activate venv and rerun the pip command.
- Model load error or version warning: delete the models folder and run `python train_model.py`.
- Charts missing: Chart.js loads from cdnjs, so connect to the internet (or save chart.umd.js into static/js and edit the script tag in base.html).
- Port in use: change the last line of app.py to `app.run(port=5001)`.
- Reset history: stop the app and delete incidents.db.

## Improving the model
Add varied rows to data/incidents.csv, run train_model.py again and restart the app. Keep the sample library sentences out of the CSV so the demo stays a fair test.
