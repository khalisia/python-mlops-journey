
from sklearn.linear_model import LinearRegression

# 1. Prepare the training data
X = [[1], [2], [3], [4], [5]]

y = [20, 40, 60, 80, 100]

# 2. Create the machine learning model
model = LinearRegression()

# 3. Train the model
model.fit(X, y)

# 4. Make a prediction
prediction = model.predict([[7]])

# 5. Display the result
print("Hours studied: 6")
print(f"Predicted exam score: {prediction[0]:.2f}")
