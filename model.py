# model.py

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression

# Load dataset
data = load_breast_cancer()
X = data.data
y = data.target

# Train model
model = LogisticRegression(max_iter=5000)
model.fit(X, y)

# Get prediction probabilities
def get_probabilities():
    return model.predict_proba(X)[:, 1]

# Get actual labels
def get_actual_labels():
    return y