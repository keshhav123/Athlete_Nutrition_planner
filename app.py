import streamlit as st
import time
import joblib
import pandas as pd

# Load the data
model = joblib.load("calorie_model.pkl")
st.set_page_config(layout="wide")

# for user input
with st.sidebar:
    
    st.header(" 👤 User Details")
    weight = st.number_input("Weight (kg)", min_value=35, max_value=150)
    height = st.number_input("Height (cm)", min_value=125, max_value=200)
    age = st.number_input("Age", min_value=10, max_value=80)
    gender = st.selectbox("Gender", ["Male", "Female"])

    st.divider()

    st.header("🎯 Fitness goals")
    activity = st.selectbox("Activity Level", ["Beginner 🟢", "Intermediate 🟡", "Advanced 🔴"])
    goal = st.selectbox("Goal", ["Bulking 💪", "Cutting 🔥", "Maintain ⚖️"])

    st.divider()

    st.header("💧 Hydration")
    workout_minutes = st.slider("Workout Duration (minutes)", 0, 180, 60)
    climate = st.radio("Climate Condition",["Normal 🌤", "Hot ☀", "Very Hot 🔥"])

st.title("Athlete Nutrition planner")

# encoding
if gender == "Male":
    gender = 1
else:
    gender = 0

if activity == "Beginner 🟢":
    activity = 1
elif activity == "Intermediate 🟡":
    activity = 2
else:
    activity = 3

if goal == "Bulking 💪":
    goal = 2
elif goal == "Cutting 🔥":
    goal = 0 
else:
    goal = 1


input_data = pd.DataFrame({
    "Weight" : [weight],
    "Height" : [height],
    "Age" : [age],
    "Goal" : [goal],
    "Gender" : [gender],
    "Activity_level" : [activity]
    
})

prediction = model.predict(input_data)
calories =  prediction[0]

# for bmi
h_m = height/100
bmi = weight/(h_m**2)

# for hydration
water_ml = weight * 40
water_ml += workout_minutes * 10

if climate == "Hot ☀":
    water_ml += 500
elif climate == "Very Hot 🔥":
    water_ml += 1000

water_liters = water_ml / 1000    
    
# for protein, carbs, fat

if activity == 1:
    pro_per_kg = 1.2
elif activity == 2:
    pro_per_kg = 1.6
else :
    pro_per_kg = 1.8

if goal == 0:
    pro_per_kg += 0.3
    c_ratio = 0.35
    f_ratio = 0.25
elif goal == 2:
    pro_per_kg += 0.2
    c_ratio = 0.50
    f_ratio = 0.30
else:
    pro_per_kg += 0.1
    c_ratio = 0.45
    f_ratio = 0.30

protein = weight * pro_per_kg
carbs = (calories * c_ratio)/4
fat =  (calories * f_ratio)/9

st.divider()

# Results
st.header("🎭 Your Results")
col4, col5 = st.columns(2)
with col4:
     st.metric("Recommended Calories 🔥" , f"{int(calories)} kcal")
with col5:
    st.metric("Hydration 💧", f"{water_liters:.2f} liter")
col1 , col2 , col3 = st.columns(3)    
with col1:     
    st.metric("Protein 💪", f"{int(protein)} g")
with col2:    
    st.metric("Carbs 🍚" ,f"{int(carbs)} g")
with col3:
    st.metric("Fat 🥑" ,f" {int(fat)} g")

st.divider()    
# for BMI analysis
st.header("🧠 BMI Analysis")    
st.metric("BMI" , f"{round(bmi,2)}")
if bmi < 18 :
    st.warning("You are Underweight. Consider bulking 💪")
elif bmi > 25 :
    st.warning("You are Overweight. Consider cutting 🔥")
else :
    st.success("Healthy BMI range ✅")  
    
st.divider()

# meal suggestion
st.header("🍽️ Suggested Meal")

if goal == 0:
    st.write("• Oats + Eggs")
    st.write("• Grilled Chicken + Salad")
    st.write("• Paneer + Veggies")
elif goal == 2:
    st.write("• Peanut Butter Sandwich")
    st.write("• Rice + Chicken")
    st.write("• Banana Shake")
else:
    st.write("• Balanced Indian Diet")
    st.write("• Dal + Rice + Sabzi")

st.subheader("💊 Suggested Supplements")  
if activity == 1:
    st.write("⁎ Whey Protein")  
    st.write("⁎ Creatine")
    st.write("⁎ Multivitamin")
elif activity == 2:
    st.write("⁎ Whey Protein")  
    st.write("⁎ Creatine")
    st.write("⁎ Multivitamin")
    st.write("⁎ Pre Workout")  
    st.write("⁎ Glucosamine")
else:
    st.write("⁎ Whey Protein")  
    st.write("⁎ Creatine")
    st.write("⁎ Multivitamin")
    st.write("⁎ Pre Workout")  
    st.write("⁎ BCAA")
    st.write("⁎ Glucosamine / Fish oil")    
            
st.divider()            
# for Macro breakdown graph
st.header("📊 Macro Breakdown") 
m_df = pd.DataFrame({
    "Macros" : ["Carbs","Protein", "Fat"],
    "Grams" : [carbs,protein,fat]
})  
st.bar_chart(m_df.set_index("Macros"))

# hydration reminder

st.divider()
st.header("💧 Hydration Reminder ")

# Reminder Interval
reminder_interval = st.selectbox(
    "Remind me every (minutes)",
    [30, 45, 60, 90]
)

# Session state initialize
if "last_reminder" not in st.session_state:
    st.session_state.last_reminder = time.time()

if "water_intake" not in st.session_state:
    st.session_state.water_intake = 0.0

# Add water button
if st.button("I Drank 250ml 💦"):
    st.session_state.water_intake += 0.25

# Progress calculation
progress = st.session_state.water_intake / water_liters

st.progress(min(progress, 1.0))

st.write(f"Consumed: {st.session_state.water_intake:.2f} L / {water_liters:.2f} L")

# Reminder Logic
current_time = time.time()

if current_time - st.session_state.last_reminder > reminder_interval * 60:
    st.warning("💧 Time to drink water!")
    st.session_state.last_reminder = current_time

# Goal Achieved
if st.session_state.water_intake >= water_liters:
    st.success("🎉 Hydration Goal Completed!")
