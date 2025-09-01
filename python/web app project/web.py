import streamlit as st
import pandas as pd

st.title("BMI calculator")

height = st.slider("enter your height (in ft):", 4.08,8.04,6.06 )
weight = st.slider("enter you weight (in kg):", 40, 200, 70,)

height_f= height * 0.3048
bmi = weight / (height_f ** 2)




st.write(f"your bmi is **{bmi:.2f}**")

st.write("### BMI Catagories ###")
if bmi < 18.5:
    st.write("- **Underweight**: BMI less than 18.5 ❌")
    st.write("⚠️ *health risk:* being underweight can weaken your immune system cause nutritional deficiencies, and lead to osteoporosis.")
    st.write("✅ *suggestion:* Consider increasing your calorie intake with a balanced diet and consulting a healthcare provider.")
elif 18.5 <= bmi < 24.9:    
    st.write("- **Normalweight**: BMI between 18.5 and 24.9 ✅")
    st.write("🎉 *great job!* your weight is in healthy range.")
    st.write("✅ *suggestion: maintain a balanced diet and regular physical activities to stay healthy. ")
elif 25 <= bmi < 29.9:
    st.write("- **Overweight**: BMI between 25 and 29.9 ⚠️")
    st.write("⚠️ *Health Risk:* Excess weight may increase the risk of heart disease, diabetes, and high blood pressure.")
    st.write("✅ *Suggestion:* Consider regular exercise and a healthy diet to maintain a balanced weight.")
else:
    st.write("- **Obesity**: BMI 30 or greater ❌")
    st.write("⚠️ *Health Risk:* High risk of heart disease, diabetes, joint problems, and other health complications.")
    st.write("✅ *Suggestion:* Consult a doctor or nutritionist for a weight management plan.")

if bmi < 16 or bmi > 35:
    st.write("🚨 **Warning:** Your BMI is significantly outside the healthy range. Please consult a healthcare professional for personalized advice.")    



