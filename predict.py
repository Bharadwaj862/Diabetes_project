import joblib
import numpy as np

# Load trained model
model = joblib.load("model/model.pkl")

# Example new sample (8 features)
sample = np.array([[2, 120, 70, 20, 79, 25.0, 0.5, 33]])
pred = model.predict(sample)[0]
prob = model.predict_proba(sample)[0,1]

print("Predicted class (1=diabetic):", int(pred))
print("Probability of diabetic:", float(prob))
