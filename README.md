# EduFinance OS

## AI-Powered Global Education Finance Intelligence Platform

EduFinance OS is a full-stack fintech + edtech platform designed to help students and families make smarter higher-education financial decisions before taking on debt.

It provides:

* Education cost forecasting
* Loan comparison
* Scholarship optimization
* ROI analysis
* Currency conversion & forex forecasting
* Study abroad planning
* Parent financial dashboards
* AI-powered financial advisory
* Counselling booking

---

# Core Vision

**Before taking educational debt, students should understand their complete financial future.**

EduFinance OS transforms fragmented financial planning into a centralized decision-making ecosystem.

---

# Features

## Authentication & User Onboarding

* Mock login system
* Home country selector
* Local storage for currency personalization
* Responsive animated login UI

---

## Student Dashboard

### Includes:

* Degree planning form
* University selection
* Tuition + living cost analysis
* Year-by-year expense forecasting
* Hidden cost estimation
* Emergency reserve recommendation
* Visa + relocation calculator
* Family payment simulator
* Government funding schemes

---

## Financial Engines

### Cost Prediction:

* Tuition
* Housing
* Food
* Travel
* Hidden fees
* Inflation projections
* Forex depreciation

### Loan Comparison:

* Federal loans
* Private loans
* Income-based loans
* Interest rates
* Repayment estimates

### Scholarship Matcher:

* Tag-based scholarship recommendations
* Funding optimization

### ROI Engine:

* Salary projections
* Debt-to-income ratio
* Safe / Cautious / Risky financial score

---

## Currency Intelligence

* Home + destination currency display
* Exchange rate tracking
* Volatility meter
* Forex projections
* Smart payment timing suggestions
* Country affordability score

---

## AI Assistant

* Scholarship guidance
* Loan advice
* ROI insights
* Cost reduction strategies
* Real-time chatbot support

---

## Supplementary Pages

### Compare Page

* Side-by-side degree comparison
* Cost vs salary vs ROI

### Planner Page

* Multi-country planning
* Destination optimization

### Parent Dashboard

* Family contribution analysis
* Funding gap tracking
* Parent affordability insights

---

# Tech Stack

## Frontend

* HTML5
* CSS3
* JavaScript (Vanilla)
* Tailwind CSS
* Chart.js

## Backend

* Python
* FastAPI
* Uvicorn

## Future-ready Database

* PostgreSQL
* MongoDB

---

# Project Structure

```txt
EduFinance-OS/
│
├── backend/
│   ├── main.py
│   ├── requirements.txt
│   ├── __init__.py
│
├── frontend/
│   ├── login.html
│   ├── dashboard.html
│   ├── compare.html
│   ├── planner.html
│   ├── parent-dashboard.html
│   └── assets/
│
└── README.md
```

---

# Backend API Endpoints

| Endpoint                              | Purpose                        |
| ------------------------------------- | ------------------------------ |
| POST /api/plan                        | Core financial planning        |
| GET /api/exchange-rates               | Currency trends                |
| GET /api/volatility                   | Forex risk                     |
| GET /api/inflation-forex              | Long-term projections          |
| GET /api/payment-timing               | Best tuition payment timing    |
| GET /api/visa-costs                   | Relocation costs               |
| GET /api/hidden-costs                 | Hidden expenses                |
| GET /api/emergency-reserve            | Emergency savings              |
| POST /api/family-payment              | Family contribution simulation |
| GET /api/affordability-score          | Country affordability          |
| GET /api/regional-roi                 | Salary ROI                     |
| POST /api/compare-degrees             | Degree comparison              |
| POST /api/planner                     | Study abroad planner           |
| GET /api/parent-view/{email}          | Parent dashboard               |
| POST /api/refresh-scholarships        | Scholarship refresh            |
| POST /api/ai-advisor                  | AI advisor                     |
| GET /api/job-market/{role}/{country}  | Job trends                     |
| GET /api/government-schemes/{country} | Aid schemes                    |
| POST /api/save-plan-immutable         | Blockchain stub                |
| POST /api/book-counselling            | Counselling booking            |

---

# Installation Guide

## 1. Clone Repository

```bash
git clone <your-repo-url>
cd EduFinance-OS
```

## 2. Install Backend Dependencies

```bash
cd backend
pip install -r requirements.txt
```

## 3. Run Backend Server

```bash
python -m uvicorn main:app --reload
```

OR from project root:

```bash
python -m uvicorn backend.main:app --reload
```

---

## 4. Run Frontend

Open:

```txt
frontend/login.html
```

---

# Deployment Plan

## Frontend:

* Netlify / Vercel

## Backend:

* Render / Railway

## Database:

* Supabase / Neon / PostgreSQL

---

# Security Roadmap

* JWT authentication
* Password hashing
* API key protection
* HTTPS deployment
* Payment gateway integration
* Role-based access control

---

# Future Enhancements

* Real scholarship APIs
* Live forex APIs
* University tuition databases
* Stripe integration
* Real counselling payments
* Predictive ML models
* Mobile app
* User profiles
* Saved plans
* PDF export
* Blockchain verification

---

# Unique Selling Proposition

## EduFinance OS = Financial GPS for Higher Education

### Users can evaluate:

**Degree → Cost → Debt → Scholarships → ROI → Risk → Best Path**

---

# Demo Highlights

* Full financial forecasting
* Dual currency intelligence
* Family planning
* AI advising
* Degree comparison
* Counselling workflows
* Parent support

---

# Contributors

### Developed by:

**Ajay and Team**

---

# License

This project is intended for educational, hackathon, and startup prototype purposes.

---

# Final Note

EduFinance OS is designed to bridge the gap between aspiration and affordability, helping students worldwide make financially responsible education decisions with confidence.
