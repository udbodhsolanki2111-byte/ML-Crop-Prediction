# ML Crop Prediction

Simple project to train a model to predict crop production from a dataset.

## Requirements

- Python 3.8+
- A virtual environment (recommended)
- Dependencies: `pandas`, `scikit-learn`, `joblib`, `matplotlib`, `seaborn`

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Code

import joblib
import pandas as pd

# Load model
model = joblib.load("models/crop_model.pkl")

crop = input("Enter Crop Name: ")
year = int(input("Enter Year: "))

# Encode crop using hash (simple method)
crop_id = abs(hash(crop)) % 1000

X = pd.DataFrame([[crop_id, year]], columns=["Particulars", "Year"])

prediction = model.predict(X)

print("Predicted Production:", prediction[0])