# transport_demand_prediction.py

# Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import warnings
warnings.filterwarnings('ignore')

# Step 2: Load Dataset
data = pd.read_csv('train_revised.csv')

# Step 3: Data Understanding
print("Data Information:")
print(data.info())
print("\nMissing Values:\n", data.isnull().sum())
print("\nData Description:\n", data.describe())

# Step 4: Exploratory Data Analysis (EDA)
plt.figure(figsize=(8,5))
sns.histplot(data['seats_sold'], bins=30, kde=True)
plt.title('Distribution of Seats Sold')
plt.xlabel('Seats Sold')
plt.show()

plt.figure(figsize=(12,6))
sns.boxplot(x='origin', y='seats_sold', data=data)
plt.title('Seats Sold per Town of Origin')
plt.xticks(rotation=45)
plt.show()

# Step 5: Feature Engineering
data['travel_date'] = pd.to_datetime(data['travel_date'])
data['day_of_week'] = data['travel_date'].dt.dayofweek
data['month'] = data['travel_date'].dt.month

if 'departure_time' in data.columns:
    data['departure_hour'] = pd.to_datetime(data['departure_time']).dt.hour

le = LabelEncoder()
data['origin_encoded'] = le.fit_transform(data['origin'])

features = ['origin_encoded', 'day_of_week', 'month']
if 'departure_hour' in data.columns:
    features.append('departure_hour')

X = data[features]
y = data['seats_sold']

# Step 6: Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 7: Model Building
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# Step 8: Model Evaluation
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"\nRoot Mean Squared Error (RMSE): {rmse:.2f}")

plt.figure(figsize=(8,5))
plt.scatter(y_test, y_pred)
plt.xlabel('Actual Seats Sold')
plt.ylabel('Predicted Seats Sold')
plt.title('Actual vs Predicted Seats Sold')
plt.show()

# Step 9: Feature Importance
importances = model.feature_importances_
feature_names = X.columns
feat_importances = pd.Series(importances, index=feature_names)
feat_importances.nlargest(10).plot(kind='barh')
plt.title('Feature Importances')
plt.show()

print("\n✅ Project completed successfully!")
