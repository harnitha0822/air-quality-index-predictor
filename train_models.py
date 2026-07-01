import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor

# Load dataset
df = pd.read_csv("datasets/city_day.csv")

# Columns used for prediction
features = [
    "PM2.5",
    "PM10",
    "NO",
    "NO2",
    "NOx",
    "NH3",
    "CO",
    "SO2",
    "O3",
    "Benzene",
    "Toluene",
    "Xylene"
]

target = "AQI"

# Keep only required columns
df = df[features + [target]]

# Fill missing feature values with median
df[features] = df[features].fillna(df[features].median())

# Remove rows where AQI is missing
df = df.dropna(subset=[target])

# Split
X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Scale
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)

# Create models folder
os.makedirs("models", exist_ok=True)

# Save scaler
joblib.dump(scaler, "models/scaler.pkl")

# Models
models = {
    "decision_tree": DecisionTreeRegressor(random_state=42),
    "linear_regression": LinearRegression(),
    "gradient_boost": GradientBoostingRegressor(random_state=42),
    "knn": KNeighborsRegressor(),
    "random_forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )
}

# Train and save
for name, model in models.items():
    model.fit(X_train_scaled, y_train)
    joblib.dump(model, f"models/{name}.pkl")
    print(f"Saved {name}.pkl")

print("\nAll models trained successfully!")