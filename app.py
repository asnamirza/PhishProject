from flask import Flask, render_template, request, redirect, url_for, flash
import os
from feature_extraction import extract_features
from model import PhishingModel
from database import DatabaseManager
from risk_assessment import calculate_risk_score

app = Flask(__name__)
app.secret_key = 'phishing_detection_secret_key'

# Initialize components
model = PhishingModel()
db = DatabaseManager()

# Train model if not exists
if not model.load_model():
    print("Training model...")
    model.train_model()

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze a single URL"""
    url = request.form.get('url', '').strip()

    if not url:
        flash('Please enter a URL to analyze.', 'error')
        return redirect(url_for('index'))

    # Validate URL format (basic)
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url

    try:
        # Extract features
        features_list, features_dict = extract_features(url)

        # Get prediction
        prediction = model.predict(features_list)
        proba = model.predict_proba(features_list)

        # Calculate risk
        risk_score, risk_level = calculate_risk_score(prediction, features_dict, proba)

        # Save to database
        db.save_scan_result(url, prediction, risk_score, risk_level, features_dict)

        # Prepare result
        result = {
            'url': url,
            'prediction': 'Phishing' if prediction == 1 else 'Legitimate',
            'risk_score': round(risk_score, 1),
            'risk_level': risk_level,
            'confidence': round(max(proba) * 100, 1),
            'features': features_dict
        }

        return render_template('result.html', result=result)

    except Exception as e:
        flash(f'Error analyzing URL: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/history')
def history():
    """View scan history"""
    scans = db.get_scan_history()
    return render_template('history.html', scans=scans)

@app.route('/scan/<int:scan_id>')
def scan_detail(scan_id):
    """View detailed scan result"""
    scan = db.get_scan_by_id(scan_id)
    if not scan:
        flash('Scan not found.', 'error')
        return redirect(url_for('history'))
    return render_template('scan_detail.html', scan=scan)

@app.route('/bulk', methods=['GET', 'POST'])
def bulk_analyze():
    """Bulk URL analysis (placeholder for future implementation)"""
    if request.method == 'POST':
        # For now, just redirect to single analysis
        flash('Bulk analysis feature coming soon. Please analyze URLs one by one.', 'info')
        return redirect(url_for('index'))

    return render_template('bulk.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)