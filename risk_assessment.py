def calculate_risk_score(prediction, features_dict, proba=None):
    """
    Calculate a risk score based on prediction and features.
    Returns a score from 0-100 and risk level.
    """
    base_score = 50  # Neutral

    # Adjust based on prediction
    if prediction == 1:  # Phishing
        base_score += 30
    else:  # Legitimate
        base_score -= 20

    # Adjust based on features
    if features_dict.get('has_https', 0) == 0:
        base_score += 15  # No HTTPS increases risk

    if features_dict.get('has_ip', 0) == 1:
        base_score += 20  # IP address in domain is suspicious

    if features_dict.get('suspicious_keywords', 0) > 2:
        base_score += 15

    if features_dict.get('url_length', 0) > 100:
        base_score += 10

    if features_dict.get('num_dots', 0) > 5:
        base_score += 10

    if features_dict.get('domain_age', 365) < 30:  # Less than 30 days
        base_score += 15

    # Use probability if available
    if proba is not None:
        phishing_prob = proba[1]  # Probability of being phishing
        base_score = base_score * (0.5 + phishing_prob * 0.5)

    # Clamp to 0-100
    risk_score = max(0, min(100, base_score))

    # Determine risk level
    if risk_score >= 70:
        risk_level = "Critical"
    elif risk_score >= 50:
        risk_level = "High"
    elif risk_score >= 30:
        risk_level = "Medium"
    elif risk_score >= 15:
        risk_level = "Low"
    else:
        risk_level = "Safe"

    return risk_score, risk_level