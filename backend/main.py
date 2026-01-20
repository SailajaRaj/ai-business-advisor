from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Home page (test)
@app.get("/")
def home():
    return {"message": "AI Business Helper is working!"}

# This box tells what data we expect from website
class BusinessData(BaseModel):
    business_type: str
    budget: str
    goal: str

@app.post("/get-advice")
def get_advice(data: BusinessData):

    if data.business_type.lower() == "bakery":
        advice = "Offer fresh items daily, promote on WhatsApp, and give small discounts."

    elif data.business_type.lower() == "clothing":
        advice = "Use Instagram reels, seasonal offers, and attractive displays."

    elif data.business_type.lower() == "salon":
        advice = "Give referral discounts, Google reviews, and combo offers."

    else:
        advice = "Focus on customer satisfaction, online promotion, and cost control."

    return {
        "advice": f"For your {data.business_type} business with a budget of {data.budget}, to achieve your goal '{data.goal}': {advice}"
    }
    advice = (
        f"For your {data.business_type} business, "
        f"with a budget of {data.budget}, "
        f"to achieve your goal '{data.goal}', "
        f"focus on customer satisfaction, online promotion, and cost control."
    )

    return {"advice": advice}