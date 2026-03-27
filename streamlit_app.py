import streamlit as st
import requests


st.title("Result Predictor")


cgpa = st.slider("CGPA (out of 10)", 0.0, 10.0, 7.0)
aptitude = st.slider("Aptitude Score (out of 100)", 0, 100, 70)
communication = st.slider("Communication Skills (1-10)", 1, 10, 5)
projects = st.slider("Number of Projects Completed", 0, 5, 2)
internships = st.slider("Number of Internships", 0, 5, 1)


if st.button("Predict"):
    url = "http://127.0.0.1:5000/predict"
    
    data = {
        'cgpa':cgpa,
        'aptitude':aptitude,
        'communication':communication,
        'projects':projects,
        'internships':internships
    }
    
    response = requests.post(url,json = data)
    result = response.json()
    
    if result['prediction'] == 1:
        st.success(" pass!")
        
    else:
        st.error("failllll")