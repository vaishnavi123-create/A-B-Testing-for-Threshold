# threshold.py

from sklearn.metrics import accuracy_score
from model import get_probabilities, get_actual_labels

# Get data
probs = get_probabilities()
y_test = get_actual_labels()

# Function to test threshold
def test_threshold(threshold):
    pred = (probs >= threshold).astype(int)
    return accuracy_score(y_test, pred)

# A/B Testing
acc1 = test_threshold(0.5)
acc2 = test_threshold(0.7)

print("Threshold 0.5 Accuracy:", acc1)
print("Threshold 0.7 Accuracy:", acc2)

if acc1 > acc2:
    print("Threshold 0.5 is Better")
else:
    print("Threshold 0.7 is Better")