from fastapi import FastAPI, File, UploadFile
from fastai.vision.all import *


app=FastAPI()

model=load_learner('/code/app/robotics_classifier.pkl')

@app.post("/predict")
async def predict(file: UploadFile= File(...)):
    contents=await file.read()
    img=PILImage.create(io.BytesIO(contents))
    predicted_class, idx, probs = model.predict(img)
    return {
        "class": str(predicted_class),
        "confidence": float(probs[idx])
    }

