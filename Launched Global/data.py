# Step 2: Load the Dataset

# Load CSV file
data = pd.read_csv('train_revised.csv')

# Show first 5 rows
print(data.head())


# Step 3: Data Understanding
# Check basic information
print(data.info())

# Check for missing values
print(data.isnull().sum())

# Basic statistics
print(data.describe())


# Step 4: Exploratory Data Analysis (EDA)
# Plot the target variable distribution
plt.figure(figsize=(8,5))
sns.histplot(data['seats_sold'], bins=30, kde=True)
plt.title('Distribution of Seats Sold')
plt.xlabel('Seats Sold')
plt.show()

# Check seats sold per route
plt.figure(figsize=(12,6))
sns.boxplot(x='origin', y='seats_sold', data=data)
plt.title('Seats Sold per Town of Origin')
plt.xticks(rotation=45)
plt.show()


# Step 5: Feature Engineering
# Convert date to datetime format
data['travel_date'] = pd.to_datetime(data['travel_date'])

# Extract features from date
data['day_of_week'] = data['travel_date'].dt.dayofweek  # Monday=0, Sunday=6
data['month'] = data['travel_date'].dt.month

# Extract departure hour if available
if 'departure_time' in data.columns:
    data['departure_hour'] = pd.to_datetime(data['departure_time']).dt.hour

# Encode categorical features
le = LabelEncoder()
data['origin_encoded'] = le.fit_transform(data['origin'])

# Drop unnecessary columns
features = ['origin_encoded', 'day_of_week', 'month']
if 'departure_hour' in data.columns:
    features.append('departure_hour')

X = data[features]
y = data['seats_sold']

print(X.head())

# Step 8: Model Evaluation
# Calculate RMSE
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
print(f"Root Mean Squared Error (RMSE): {rmse:.2f}")

# Plot actual vs predicted
plt.figure(figsize=(8,5))
plt.scatter(y_test, y_pred)
plt.xlabel('Actual Seats Sold')
plt.ylabel('Predicted Seats Sold')
plt.title('Actual vs Predicted Seats Sold')
plt.show()


# Step 9: Feature Importance
# Plot Feature Importance
importances = model.feature_importances_
feature_names = X.columns

feat_importances = pd.Series(importances, index=feature_names)
feat_importances.nlargest(10).plot(kind='barh')
plt.title('Feature Importances')
plt.show()

