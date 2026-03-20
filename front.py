import streamlit as st
import requests

st.title('Diabetes Prediction')

api_url = 'http://127.0.0.1:8001/predict'

Pregnancies = st.number_input('Pregnancies', min_value=0, step=1)
Glucose = st.number_input('Glucose', min_value=0.0)
BloodPressure = st.number_input('BloodPressure', min_value=0.0)
SkinThickness = st.number_input('SkinThickness', min_value=0.0)
Insulin = st.number_input('Insulin', min_value=0.0)
BMI = st.number_input('BMI', min_value=0.0)
DiabetesPedigreeFunction = st.number_input('DiabetesPedigreeFunction', min_value=0.0)
Age = st.number_input('Age', min_value=0, step=1)

diabetes_data = {
    "Pregnancies": Pregnancies,
    "Glucose": Glucose,
    "BloodPressure": BloodPressure,
    "SkinThickness": SkinThickness,
    "Insulin": Insulin,
    "BMI": BMI,
    "DiabetesPedigreeFunction": DiabetesPedigreeFunction,
    "Age": Age
}

if st.button('Predict'):
    try:
        response = requests.post(api_url, json=diabetes_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            st.success(result['prediction'])
        else:
            st.error(f'Ошибка API: {response.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')