import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

# Import preprocessing function
from preprocessing import preprocess

# Load processed dataset
data = preprocess()

# Encode crop names
le = LabelEncoder()
data['Particulars'] = le.fit_transform(data['Particulars'])

# Features and target
X = data[['Particulars', 'Year']]
y = data['Production']

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestRegressor()

model.fit(X_train, y_train)

# Model accuracy
score = model.score(X_test, y_test)

print("Model Accuracy:", score)

# Save model
joblib.dump(model, "models/crop_model.pkl")

print("Model saved successfully!")