# backend/main.py
import math, json, hashlib, random
from datetime import datetime, timedelta
from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["https://edufinance-os.netlify.app"], allow_methods=["*"], allow_headers=["*"])

# ---------- Models ----------
class StudentProfile(BaseModel):
    country: str
    degree: str
    university: str
    specialization: str
    annual_tuition: float
    living_preference: str
    savings: float

class CompareRequest(BaseModel):
    profile: StudentProfile
    compare_with: str

class PlannerRequest(BaseModel):
    profile: StudentProfile
    target_countries: list[str]

class FamilyPaymentRequest(BaseModel):
    home_country: str
    destination_country: str
    monthly_contribution_home: float
    tuition_annual_usd: float

class AIRequest(BaseModel):
    prompt: str

@app.post("/api/ai-advisor")
async def ai_advisor(req: AIRequest):
    # Simple rule‑based advisor (replace with OpenAI later)
    prompt = req.prompt.lower()
    if "scholarship" in prompt:
        reply = "Look for merit‑based and need‑based scholarships. Update your profile in the dashboard to get personalised matches."
    elif "loan" in prompt:
        reply = "Compare federal and private loans. Federal loans often have lower interest rates and income‑based repayment options."
    elif "salary" in prompt or "roi" in prompt:
        reply = "On average, STEM master’s graduates earn between $70,000 and $110,000 depending on location and demand."
    elif "cost" in prompt or "tuition" in prompt:
        reply = "Total cost includes tuition, living expenses, and hidden fees. Use the calculator to see a detailed breakdown."
    elif "visa" in prompt:
        reply = "Visa fees vary by country. Check the ‘Visa & Relocation’ section in your dashboard for a breakdown."
    else:
        reply = "I'm here to help with education costs, scholarships, loans, and ROI. Ask me anything about your financial plan!"
    return {"reply": reply}

# ---------- Static Data (extended) ----------
LIVING_COSTS = {
    "US": {"on_campus": 12000, "shared": 8000, "private": 15000},
    "UK": {"on_campus": 10000, "shared": 7000, "private": 14000},
    "CA": {"on_campus": 9000, "shared": 6000, "private": 13000},
    "AU": {"on_campus": 11000, "shared": 7500, "private": 14000},
    "DE": {"on_campus": 8000, "shared": 5000, "private": 11000},
}

AVERAGE_SALARIES = {
    ("US","Computer Science","masters"): 90000,
    ("UK","Computer Science","masters"): 45000,
    ("CA","Computer Science","masters"): 65000,
    ("AU","Computer Science","masters"): 60000,
    ("DE","Computer Science","masters"): 55000,
}

SCHOLARSHIPS = [
    {"name":"STEM Women Scholarship","amount":10000,"tags":["women","stem"],"deadline":"2026-09-01","country":"US"},
    {"name":"DAAD STEM Masters","amount":12000,"tags":["stem","masters","international"],"deadline":"2026-12-01","country":"DE"},
    {"name":"Commonwealth Scholarship","amount":15000,"tags":["commonwealth","masters"],"deadline":"2027-01-15","country":"UK"},
]

LOAN_OPTIONS = [
    {"name":"Federal Student Loan","rate":0.055,"term":10},
    {"name":"Private Bank Loan","rate":0.072,"term":10},
    {"name":"Government Income-Based","rate":0.045,"term":15},
]

# ---------- Helper Functions ----------
def estimate_living(country, preference):
    return LIVING_COSTS.get(country, {}).get(preference, 8000)

def forecast_cost(profile: StudentProfile):
    duration = 4 if profile.degree == "bachelors" else (2 if profile.degree == "masters" else 5)
    yearly_living = estimate_living(profile.country, profile.living_preference)
    inflation = 0.03
    total = 0
    breakdown = []
    for yr in range(duration):
        mult = (1 + inflation) ** yr
        tuition = profile.annual_tuition * mult
        living = yearly_living * mult
        total_yr = tuition + living
        breakdown.append({"year": yr+1, "tuition": round(tuition,0), "living": round(living,0), "total": round(total_yr,0)})
        total += total_yr
    loan_needed = max(0, total - profile.savings)

    loan_scenarios = []
    for opt in LOAN_OPTIONS:
        r = opt["rate"]
        n = opt["term"] * 12
        if r > 0:
            monthly = loan_needed * (r/12 * (1+r/12)**n) / ((1+r/12)**n - 1)
        else:
            monthly = loan_needed / n
        total_repay = monthly * n
        loan_scenarios.append({
            "lender": opt["name"],
            "interest_rate": f"{opt['rate']*100:.1f}%",
            "monthly_payment": round(monthly,0),
            "total_repayment": round(total_repay,0)
        })

    # Scholarship matches
    user_tags = [profile.specialization.lower(), profile.degree.lower(), profile.country.lower()]
    matches = []
    for s in SCHOLARSHIPS:
        score = len(set(s["tags"]) & set(user_tags))
        if score > 0 and (s["country"] == "any" or s["country"] == profile.country):
            matches.append({**s, "match_score": score})
    matches.sort(key=lambda x: x["match_score"], reverse=True)
    top_scholarships = matches[:3]

    # ROI
    salary_key = (profile.country, profile.specialization, profile.degree)
    avg_salary = AVERAGE_SALARIES.get(salary_key, 50000)
    annual_debt_service = loan_needed * 0.08
    debt_to_income = annual_debt_service / max(avg_salary, 1)
    if debt_to_income < 0.1:
        risk = "Safe"
    elif debt_to_income < 0.2:
        risk = "Cautious"
    else:
        risk = "Risky"

    return {
        "total_cost": round(total,0),
        "loan_needed": round(loan_needed,0),
        "yearly_breakdown": breakdown,
        "loan_scenarios": loan_scenarios,
        "scholarship_matches": top_scholarships,
        "roi": {
            "average_starting_salary": avg_salary,
            "debt_to_income_ratio": round(debt_to_income, 3),
            "risk_level": risk
        }
    }

# ---------- API Endpoints ----------
@app.post("/api/plan")
async def get_plan(profile: StudentProfile):
    return forecast_cost(profile)

# 1. Live Exchange Rates (mock with trend)
@app.get("/api/exchange-rates")
async def exchange_rates(base: str = "USD", target: str = "INR"):
    # Simulated current rate and 30-day trend
    rates = {
        ("USD","INR"): 83.5,
        ("USD","EUR"): 0.93,
        ("USD","GBP"): 0.79,
        ("USD","CAD"): 1.37,
        ("USD","AUD"): 1.53,
    }
    current = rates.get((base, target), 1.0)
    # Generate a 30-day trend (slight random walk)
    trend = []
    val = current * 0.98
    for i in range(30):
        val += random.uniform(-0.005, 0.01) * current
        trend.append(round(val, 4))
    # Trend direction
    direction = "Strengthening" if trend[-1] > trend[0] else "Weakening"
    return {
        "base": base,
        "target": target,
        "current_rate": current,
        "trend_30_days": trend,
        "direction": direction,
        "change_percent": round((trend[-1]/trend[0] - 1)*100, 2)
    }

# 2. Currency Volatility Risk Meter
@app.get("/api/volatility")
async def volatility(base: str = "USD", target: str = "INR"):
    # Mock volatility index (0-1)
    vol = random.uniform(0.1, 0.8)
    level = "Low" if vol < 0.3 else "Moderate" if vol < 0.6 else "High"
    return {"base": base, "target": target, "volatility_index": round(vol, 2), "risk_level": level}

# 3. Inflation + Forex Projection
@app.get("/api/inflation-forex")
async def inflation_forex(country: str = "US"):
    data = {
        "US": {"tuition_inflation": 0.04, "currency_depreciation": 0.01},
        "UK": {"tuition_inflation": 0.03, "currency_depreciation": 0.02},
        "DE": {"tuition_inflation": 0.01, "currency_depreciation": 0.005},
        "IN": {"tuition_inflation": 0.06, "currency_depreciation": 0.03},
    }
    d = data.get(country, {"tuition_inflation": 0.03, "currency_depreciation": 0.02})
    return {
        "country": country,
        "projected_tuition_inflation_annual": d["tuition_inflation"],
        "projected_currency_depreciation_annual": d["currency_depreciation"],
        "five_year_cost_increase": round((1+d["tuition_inflation"])**5 - 1, 3),
        "five_year_forex_loss": round((1+d["currency_depreciation"])**5 - 1, 3)
    }

# 4. Smart Payment Timing Advisor
@app.get("/api/payment-timing")
async def payment_timing(base: str = "USD", target: str = "INR", amount_usd: float = 10000):
    # Simulate best/worst days based on trend
    rates = [83.5 + random.uniform(-0.5, 0.5) for _ in range(30)]
    best_rate = max(rates)
    worst_rate = min(rates)
    current_rate = rates[0]
    best_savings = (best_rate - current_rate) * amount_usd
    advice = f"Pay within the next 7 days to save up to {int(abs(best_savings))} {target}." if best_savings > 0 else "Rates are stable. No urgency."
    return {
        "best_rate": round(best_rate, 2),
        "worst_rate": round(worst_rate, 2),
        "potential_savings": round(abs(best_savings), 2),
        "advice": advice
    }

# 5. Visa + Relocation Calculator
@app.get("/api/visa-costs")
async def visa_costs(country: str = "US"):
    costs = {
        "US": {"visa_fee": 510, "sevis": 350, "flight": 1200, "insurance": 2000, "initial_setup": 3000},
        "UK": {"visa_fee": 490, "ihs": 624, "flight": 800, "insurance": 1800, "initial_setup": 2500},
        "DE": {"visa_fee": 75, "blocked_account": 11208, "flight": 700, "insurance": 1100, "initial_setup": 2000},
    }
    return costs.get(country, {"visa_fee": 500, "flight": 1000, "insurance": 1500, "initial_setup": 2500})

# 6. Hidden International Costs
@app.get("/api/hidden-costs")
async def hidden_costs(country: str = "US"):
    hidden = {
        "US": {"security_deposit": 500, "local_transport_monthly": 100, "books_supplies": 1200, "medical_exam": 300},
        "UK": {"security_deposit": 400, "council_tax": 150, "books_supplies": 800, "nhs_surcharge": 624},
        "DE": {"semester_fee": 300, "public_transport_semester": 200, "books_supplies": 500, "health_insurance": 1100},
    }
    return hidden.get(country, {"deposit": 400, "transport": 100, "books": 1000, "medical": 500})

# 7. Emergency Reserve Recommendation
@app.get("/api/emergency-reserve")
async def emergency_reserve(country: str = "US", total_cost_usd: float = 100000):
    # Recommend 15% of total cost for emergencies
    amount = total_cost_usd * 0.15
    return {"recommended_reserve_usd": round(amount, 0), "purpose": "Covers currency crashes, delayed funds, or unexpected tuition hikes."}

# 8. Family Payment Simulation
@app.post("/api/family-payment")
async def family_payment(req: FamilyPaymentRequest):
    exchange = {"US": 1, "UK": 0.79, "DE": 0.93, "IN": 83.5}
    rate = exchange.get(req.destination_country, 1)
    home_monthly = req.monthly_contribution_home
    # Convert home contribution to destination currency
    dest_equivalent = home_monthly / exchange.get(req.home_country, 1) * rate
    annual_tuition_dest = req.tuition_annual_usd * rate
    coverage = (dest_equivalent * 12) / annual_tuition_dest
    return {
        "monthly_contribution_home": home_monthly,
        "monthly_contribution_dest_currency": round(dest_equivalent, 2),
        "annual_tuition_dest": round(annual_tuition_dest, 2),
        "coverage_percent": round(coverage * 100, 1),
        "shortfall_dest": round(max(0, annual_tuition_dest - dest_equivalent*12), 2)
    }

# 9. Country Affordability Score (composite)
@app.get("/api/affordability-score")
async def affordability_score(country: str = "US"):
    scores = {
        "US": 65,
        "UK": 55,
        "CA": 72,
        "AU": 60,
        "DE": 85,
    }
    return {"country": country, "score": scores.get(country, 70), "description": "Based on tuition, living, salary, and visa ease."}

# 10. Regional Salary ROI (multi-country)
@app.post("/api/regional-roi")
async def regional_roi(specialization: str, degree: str):
    results = []
    for country in ["US","UK","CA","AU","DE"]:
        salary = AVERAGE_SALARIES.get((country,specialization,degree), 50000)
        living = estimate_living(country, "shared")
        tuition = {"US":55000,"UK":30000,"CA":28000,"AU":35000,"DE":3000}.get(country, 20000)
        duration = 2 if degree == "masters" else 4
        total_cost = sum((tuition+living)*((1.03)**y) for y in range(duration))
        roi = salary * 0.9 - total_cost  # assuming 90% employment
        results.append({"country": country, "total_cost": round(total_cost,0), "avg_salary": salary, "estimated_roi": round(roi,0)})
    return results

@app.get("/api/job-market/{role}/{country}")
async def job_market(role: str, country: str):
    # Mock data for MVP – replace with real API later
    return {
        "role": role,
        "country": country,
        "open_positions": 12500,
        "avg_salary": 87000,          # USD base
        "demand_trend": "Growing"
    }

@app.get("/api/government-schemes/{country}")
async def government_schemes(country: str):
    schemes_data = {
        "US": [
            {"name": "Federal Pell Grant", "benefit": "Up to $6,495/year", "link": "https://studentaid.gov"}
        ],
        "UK": [
            {"name": "Tuition Fee Loan", "benefit": "Covers full tuition", "link": "https://www.gov.uk/student-finance"}
        ],
        "DE": [
            {"name": "BAföG", "benefit": "Up to €861/month", "link": "https://www.bafög.de"}
        ],
        "CA": [
            {"name": "Canada Student Grant", "benefit": "Up to $6,000/year", "link": "https://www.canada.ca/en/employment-social-development/services/education/student-grant.html"}
        ],
        "AU": [
            {"name": "HELP Loan", "benefit": "Income‑contingent loan", "link": "https://www.studyassist.gov.au"}
        ]
    }
    return schemes_data.get(country, [])

@app.post("/api/book-counselling")
async def book_counselling(data: dict):
    # Simulate booking – in production, save to DB and process payment
    # Expected fields: fullname, email, date, time, message
    return {
        "status": "success",
        "message": f"Counselling session booked for {data.get('fullname')} on {data.get('date')} at {data.get('time')}."
    }

@app.get("/")
def root():
    return {"message": "EduFinance OS API is live"}