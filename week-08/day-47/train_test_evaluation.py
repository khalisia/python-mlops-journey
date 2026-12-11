
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# 1. Prepare the dataset
X = [
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10],
    [11], [12], [13], [14], [15]
]

y = [
    20, 35, 45, 55, 70,
    78, 92, 98, 115, 120,
    135, 142, 155, 165, 178
]

# 2. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 3. Create the model
model = LinearRegression()

# 4. Train the model using training data
model.fit(X_train, y_train)

# 5. Make predictions using testing data
predictions = model.predict(X_test)

# 6. Evaluate the model
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

# 7. Display results
print("===== MODEL EVALUATION =====")

print(f"Training records: {len(X_train)}")
print(f"Testing records: {len(X_test)}")

print(f"MAE: {mae:.2f}")
print(f"MSE: {mse:.2f}")
print(f"R2 Score: {r2:.2f}")

# 8. Compare actual and predicted values
print("\n===== PREDICTIONS =====")

for actual, predicted in zip(y_test, predictions):
    print(f"Actual: {actual}, Predicted: {predicted:.2f}")
