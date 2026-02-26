import numpy as np
import pandas as pd

np.random.seed(42)
n = 500
+3
data = {
    "Weight" : np.random.randint(35,150,n),
    "Height" : np.random.uniform(125,200,n),
    "Age" : np.random.randint(10,60,n),
    "Gender" : np.random.choice([0,1],n), # 0 = female , 1 = male
    "Activity_level" : np.random.randint(1,3,n), # 1 = beginner , 2 = intermediate , 3 = advanced
    "Goal" : np.random.choice([0,2],n) # 0 = cutting , 1 = maintain , 2 = bulking
}
# for calculate calorie we use "miffilin st.joer formula"
def calculate_calories(row):
    if row['Gender'] == 1:
        bmr = 10*row['Weight'] + 6.25*row['Height'] - 5*row['Age'] + 5
    else:
        bmr = 10*row['Weight'] + 6.25*row['Height'] - 5*row['Age'] - 161

    if row['Activity_level'] == 1:
        multiplier = 1.375
    elif row['Activity_level'] == 2:
        multiplier = 1.55
    else :
        multiplier = 1.9

    calories = bmr * multiplier
    
    return calories


df = pd.DataFrame(data)
df['Calories'] = df.apply(calculate_calories, axis = 1) 
print(df.head())

df.to_csv("nutrition_dataset.csv",index = False)

