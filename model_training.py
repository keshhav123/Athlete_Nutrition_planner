import pandas as pd
import joblib
# Here we load the dataset
df = pd.read_csv("nutrition_dataset.csv")
print(df.head())

x = df[['Weight','Height','Age','Goal','Gender','Activity_level']]
y = df['Calories']
# Then we train the data 
from sklearn.model_selection import train_test_split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

from sklearn.linear_model import LinearRegression
model = LinearRegression()
model.fit(x_train, y_train)
# By this we save our trained model
joblib.dump(model, "calorie_model.pkl")

y_pred = model.predict(x_test)
# Then we check our model's accuracy
from sklearn.metrics import mean_absolute_error,r2_score
error = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean_Absolute_Error", error)
print("R2_Score", r2)
