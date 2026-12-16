import re
from urllib.parse import urlparse

def extract_features(url):
    """
    Extract features from a URL for phishing detection.
    Based on the features mentioned in the literature review.
    """
    features = {}

    # URL-based features
    features['url_length'] = len(url)
    features['num_dots'] = url.count('.')
    features['num_hyphens'] = url.count('-')
    features['num_underscores'] = url.count('_')
    features['num_slashes'] = url.count('/')
    features['num_question_marks'] = url.count('?')
    features['num_equals'] = url.count('=')
    features['num_at_symbols'] = url.count('@')
    features['num_ampersands'] = url.count('&')
    features['num_percent'] = url.count('%')
    features['has_https'] = 1 if url.startswith('https://') else 0
    features['has_http'] = 1 if url.startswith('http://') else 0
    features['has_www'] = 1 if 'www.' in url else 0

    # Parse URL
    try:
        parsed = urlparse(url)
        domain = parsed.netloc
        path = parsed.path
        query = parsed.query

        features['domain_length'] = len(domain)
        features['path_length'] = len(path)
        features['query_length'] = len(query)

        # Check if domain has IP address
        features['has_ip'] = 1 if re.match(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', domain) else 0

        # Suspicious keywords in URL
        suspicious_keywords = ['login', 'verify', 'account', 'secure', 'bank', 'password', 'update']
        features['suspicious_keywords'] = sum(1 for keyword in suspicious_keywords if keyword in url.lower())

        # Domain features (simplified, as WHOIS requires external API)
        features['domain_age'] = 0  # Placeholder, would need WHOIS lookup
        features['num_subdomains'] = domain.count('.') - 1 if domain else 0

    except:
        # If parsing fails, set defaults
        features['domain_length'] = 0
        features['path_length'] = 0
        features['query_length'] = 0
        features['has_ip'] = 0
        features['suspicious_keywords'] = 0
        features['domain_age'] = 0
        features['num_subdomains'] = 0

    # Convert to list for model input
    feature_list = [
        features['url_length'],
        features['num_dots'],
        features['num_hyphens'],
        features['num_underscores'],
        features['num_slashes'],
        features['num_question_marks'],
        features['num_equals'],
        features['num_at_symbols'],
        features['num_ampersands'],
        features['num_percent'],
        features['has_https'],
        features['has_http'],
        features['has_www'],
        features['domain_length'],
        features['path_length'],
        features['query_length'],
        features['has_ip'],
        features['suspicious_keywords'],
        features['domain_age'],
        features['num_subdomains']
    ]

    return feature_list, features