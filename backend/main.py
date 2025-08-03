# Marketing Analytics Budgeting Application

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from paid import PaidMarketingProjection
from organic import OrganicProjection

app = FastAPI()

# ---------- SCHEMAS ----------
class PaidSpendInput(BaseModel):
    monthly_spend: Dict[int, Dict[str, float]]  # {1: {"meta": 2000, "search": 3000}, 2: {...}}
    channel_mode: Dict[str, str]  # {"meta": "lead", "search": "direct"}
    roas: Dict[str, float]        # {"search": 3.0, "pmax": 2.5}
    cpl: Dict[str, float]         # {"meta": 50}
    aov: float = 50.0             # average order value

class OrganicLiftInput(BaseModel):
    organic_lift_pct: float = 0.2  # 20% of paid revenue

class ProjectionInput(BaseModel):
    paid: PaidSpendInput
    organic: OrganicLiftInput

# ---------- ROUTES ----------
@app.post("/projection")
def get_projection(input: ProjectionInput):
    # 1. Run Paid Projection
    paid_proj = PaidMarketingProjection(
        monthly_spend=input.paid.monthly_spend,
        channel_mode=input.paid.channel_mode,
        roas=input.paid.roas,
        cpl=input.paid.cpl,
        aov=input.paid.aov
    )
    paid_results = paid_proj.run_projection()

    # 2. Run Organic Projection using paid revenue
    paid_revenue_by_month = {m: data["total_revenue"] for m, data in paid_results["monthly"].items()}
    organic_proj = OrganicProjection(
        paid_revenue_by_month=paid_revenue_by_month,
        organic_lift_pct=input.organic.organic_lift_pct
    )
    organic_results = organic_proj.run_projection()

    # 3. Combine results
    combined_monthly = {
        month: {
            "paid_revenue": paid_revenue_by_month[month],
            "organic_revenue": organic_results["monthly"][month]["organic_revenue"],
            "total_revenue": organic_results["monthly"][month]["total_revenue"]
        }
        for month in paid_revenue_by_month
    }

    return {
        "paid": paid_results,
        "organic": organic_results,
        "combined": {
            "monthly": combined_monthly,
            "total_combined_revenue": organic_results["total_combined"]
        }
    }