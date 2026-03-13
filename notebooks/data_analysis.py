import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset (path relative to this script)
DATA_PATH = Path(__file__).resolve().parent.parent / "dataset" / "produce.csv"
data = pd.read_csv(DATA_PATH)

print("First 5 rows:")
print(data.head())

print("\nDataset Info:")
print(data.info())

print("\nMissing Values:")
print(data.isnull().sum())

print("\nStatistics:")
print(data.describe())

# Install matplotlib if not already installed
import subprocess
import sys
subprocess.check_call([sys.executable, "-m", "pip", "install", "matplotlib"])