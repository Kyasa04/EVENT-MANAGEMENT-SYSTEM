import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import MinMaxScaler
import numpy as np
import os

print("🔍 Current working directory:", os.getcwd())

if not os.path.exists("data"):
    print("❌ 'data' folder not found! Please create it and put event_data file inside.")
else:
    print("📂 Files inside 'data' folder:", os.listdir("data"))

# ---------- LOAD DATA ----------
data = None
try:
    data = pd.read_excel("data/event_data.xlsx", engine="openpyxl")
    print("✅ Loaded Excel file: data/event_data.xlsx")
except Exception:
    data = pd.read_csv("data/event_data.csv")
    print("✅ Loaded CSV file: data/event_data.csv")

# ---------- CLEAN COLUMN NAMES ----------
data.columns = data.columns.str.strip().str.lower()
print("🧾 Columns in dataset:", data.columns.tolist())

# Rename to match model expectations
data = data.rename(columns={
    'guest_count': 'invited_guest',
    'cost': 'estimated_cost'
})

# Check again
print("✅ After renaming, columns are:", data.columns.tolist())

# ---------- FEATURE PREPARATION ----------
vectorizer_type = TfidfVectorizer()
vectorizer_loc = TfidfVectorizer()

X_type = vectorizer_type.fit_transform(data['event_type'].astype(str))
X_loc = vectorizer_loc.fit_transform(data['location'].astype(str))

# Combine numeric features
X_num = data[['invited_guest', 'budget']].fillna(0).values
scaler = MinMaxScaler()
X_num_scaled = scaler.fit_transform(X_num)

# Combine all features into one training set
X = np.hstack((X_type.toarray(), X_loc.toarray(), X_num_scaled))

# Target variables
y_cost = data['estimated_cost']
y_att = data['attendance']

# ---------- TRAIN MODELS ----------
cost_model = LinearRegression().fit(X, y_cost)
att_model = LinearRegression().fit(X, y_att)

print(f"✅ Models trained successfully on {len(data)} events.")
print("💡 Ready to make predictions!")

# ---------- PREDICTION FUNCTIONS ----------
def predict_cost(etype, loc, guests, budget):
    """Predict event cost based on event details"""
    type_vec = vectorizer_type.transform([etype])
    loc_vec = vectorizer_loc.transform([loc])
    num_vec = scaler.transform([[guests, budget]])
    X_new = np.hstack((type_vec.toarray(), loc_vec.toarray(), num_vec))
    result = round(cost_model.predict(X_new)[0], 2)
    print(f"💰 Predicted cost for '{etype}' at '{loc}': ₹{result}")
    return result

def predict_attendance(etype, guests, loc="Default", budget=30000):
    """Predict attendance based on event details"""
    type_vec = vectorizer_type.transform([etype])
    loc_vec = vectorizer_loc.transform([loc])
    num_vec = scaler.transform([[guests, budget]])
    X_new = np.hstack((type_vec.toarray(), loc_vec.toarray(), num_vec))
    result = round(att_model.predict(X_new)[0])
    print(f"👥 Predicted attendance for '{etype}': {result} people")
    return result
