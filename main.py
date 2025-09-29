"""
🏡 House Price Prediction using Random Forest

Author: Rutamber Sharma
Description: 
This project predicts house prices using a Random Forest model.
It uses Housing dataset format (data.csv).
This course is inspired from Kaggle ML Beginner course and its Iowa House Pricing dataset competition.
"""

# --- Imports ---
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

# --- Load Training Data ---
train_path = "data.csv"   
home_data = pd.read_csv(train_path)

# Target variable
y = home_data["SalePrice"]

# Features to use for training
features = [
    "LotArea",
    "YearBuilt",
    "1stFlrSF",
    "2ndFlrSF",
    "FullBath",
    "BedroomAbvGr",
    "TotRmsAbvGrd"
]
X = home_data[features]

# --- Train/Validation Split ---
train_X, val_X, train_y, val_y = train_test_split(X, y, random_state=1)

# --- Define and Train Model ---
rf_model = RandomForestRegressor(random_state=1, n_estimators=100)
rf_model.fit(train_X, train_y)

# --- Validate Model ---
val_preds = rf_model.predict(val_X)
val_mae = mean_absolute_error(val_y, val_preds)
print(f"Validation MAE: {val_mae:,.0f}")

# --- Retrain on Full Data ---
final_model = RandomForestRegressor(random_state=1, n_estimators=100)
final_model.fit(X, y)

# --- Load Test Data ---
test_path = "data.csv"
test_data = pd.read_csv(test_path)
test_X = test_data[features]

# --- Generate Predictions ---
test_preds = final_model.predict(test_X)

# --- Save Predictions ---
output = pd.DataFrame({
    "Id": test_data["Id"],
    "SalePrice": test_preds
})
output.to_csv("submission.csv", index=False)

print("✅ House Prices predictions saved to submission.csv")
