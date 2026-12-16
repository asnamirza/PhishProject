import pickle
import os
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np

class PhishingModel:
    def __init__(self):
        self.model = None
        self.model_path = 'phishing_model.pkl'

    def create_sample_data(self):
        """
        Create a sample dataset for demonstration.
        In a real scenario, use actual phishing/legitimate URL datasets.
        """
        np.random.seed(42)

        # Generate sample features for legitimate URLs
        legit_features = []
        for _ in range(1000):
            features = [
                np.random.randint(20, 100),  # url_length
                np.random.randint(1, 5),     # num_dots
                np.random.randint(0, 3),     # num_hyphens
                np.random.randint(0, 2),     # num_underscores
                np.random.randint(1, 5),     # num_slashes
                np.random.randint(0, 2),     # num_question_marks
                np.random.randint(0, 3),     # num_equals
                0,                           # num_at_symbols
                np.random.randint(0, 2),     # num_ampersands
                np.random.randint(0, 5),     # num_percent
                1,                           # has_https
                0,                           # has_http
                np.random.randint(0, 2),     # has_www
                np.random.randint(10, 30),   # domain_length
                np.random.randint(1, 20),    # path_length
                np.random.randint(0, 10),    # query_length
                0,                           # has_ip
                np.random.randint(0, 2),     # suspicious_keywords
                np.random.randint(100, 1000), # domain_age
                np.random.randint(0, 2)      # num_subdomains
            ]
            legit_features.append(features)

        # Generate sample features for phishing URLs
        phishing_features = []
        for _ in range(1000):
            features = [
                np.random.randint(50, 200),  # url_length (longer)
                np.random.randint(3, 10),    # num_dots (more)
                np.random.randint(1, 5),     # num_hyphens
                np.random.randint(1, 4),     # num_underscores
                np.random.randint(2, 8),     # num_slashes
                np.random.randint(1, 4),     # num_question_marks
                np.random.randint(1, 5),     # num_equals
                np.random.randint(0, 2),     # num_at_symbols
                np.random.randint(1, 4),     # num_ampersands
                np.random.randint(1, 10),    # num_percent
                np.random.randint(0, 2),     # has_https (less likely)
                np.random.randint(0, 2),     # has_http
                np.random.randint(0, 2),     # has_www
                np.random.randint(20, 50),   # domain_length
                np.random.randint(5, 30),    # path_length
                np.random.randint(5, 20),    # query_length
                np.random.randint(0, 2),     # has_ip
                np.random.randint(2, 5),     # suspicious_keywords (more)
                np.random.randint(0, 100),   # domain_age (younger)
                np.random.randint(1, 4)      # num_subdomains
            ]
            phishing_features.append(features)

        X = np.array(legit_features + phishing_features)
        y = np.array([0] * 1000 + [1] * 1000)  # 0: legitimate, 1: phishing

        return X, y

    def train_model(self):
        """
        Train the phishing detection model.
        """
        print("Creating sample dataset...")
        X, y = self.create_sample_data()

        print("Splitting dataset...")
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        print("Training model...")
        # Use GradientBoostingClassifier (similar to XGBoost)
        self.model = GradientBoostingClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)

        # Evaluate
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        print(f"Model accuracy: {accuracy:.2f}")

        # Save model
        with open(self.model_path, 'wb') as f:
            pickle.dump(self.model, f)
        print("Model saved.")

    def load_model(self):
        """
        Load the trained model.
        """
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                self.model = pickle.load(f)
            return True
        return False

    def predict(self, features):
        """
        Predict if URL is phishing.
        Returns: 0 (legitimate) or 1 (phishing)
        """
        if self.model is None:
            if not self.load_model():
                raise ValueError("Model not trained or loaded.")
        prediction = self.model.predict([features])[0]
        return prediction

    def predict_proba(self, features):
        """
        Get prediction probabilities.
        """
        if self.model is None:
            if not self.load_model():
                raise ValueError("Model not trained or loaded.")
        proba = self.model.predict_proba([features])[0]
        return proba  # [prob_legitimate, prob_phishing]