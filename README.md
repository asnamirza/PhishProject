# PhishProject — AI-Powered Phishing URL Detection System

A machine learning web application that analyzes URLs and calculates a risk score to detect phishing websites.

## Features
- Extracts URL-based features (length, dots, HTTPS, subdomains, special characters, entropy, TLD, etc.)
- Uses a trained Random Forest model (`phishing_model.pkl`)
- Generates a risk score with risk levels (Low / Medium / High / Critical)
- Flask web interface with scan history stored in SQLite

## Tech Stack
- Python, Flask
- scikit-learn
- SQLite
- HTML / CSS / JavaScript

## Project Structure
- `app.py` — Flask application entry point
- `feature_extraction.py` — URL feature extraction
- `model.py` / `phishing_model.pkl` — ML model and training logic
- `risk_assessment.py` — risk score calculation
- `database.py` — SQLite database handling
- `templates/` & `static/` — frontend files

## Setup & Run
```bash
pip install -r requirements.txt
python app.py
