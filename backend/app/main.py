from fastapi import FastAPI

app = FastAPI(
    title="NutriVision AI",
    description="Food Recognition and Nutrition Advisor API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to NutriVision AI 🚀"
    }