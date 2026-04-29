import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset safely
file_path = os.path.join("data", "water_potability.csv")

if not os.path.exists(file_path):
    raise FileNotFoundError("❌ Dataset missing. Check data folder.")

data = pd.read_csv(file_path)

# Features & target
X = data.drop("Potability", axis=1)
y = data["Potability"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/model.pkl")

print("✅ Model trained and saved successfully!")