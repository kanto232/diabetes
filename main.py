from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib

diabetes_app = FastAPI()
model = joblib.load("log_model.pkl")
scaler = joblib.load("scaler.pkl")

class DiabetesSchema(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


@diabetes_app.post("/predict")
async def predict(diabetes: DiabetesSchema):
    diabetes_dict = diabetes.model_dump()
    features = [diabetes_dict['Pregnancies'], diabetes_dict['Glucose'], diabetes_dict['BloodPressure'], diabetes_dict['SkinThickness'], diabetes_dict['Insulin'], diabetes_dict['BMI'], diabetes_dict['DiabetesPedigreeFunction'], diabetes_dict['Age']]
    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]
    final_pred = 'Diabetes' if pred == 1 else 'No Diabetes'
    return {"prediction": final_pred}

if __name__ == '__main__':
    uvicorn.run(diabetes_app, host='127.0.0.1', port=8001)