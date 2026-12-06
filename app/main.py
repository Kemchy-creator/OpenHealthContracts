from datetime import date
from decimal import Decimal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title='OpenHealthContracts', version='0.1.0')

class Contract(BaseModel):
    name: str
    budget: Decimal = Field(gt=0)
    committed: Decimal = Field(ge=0)
    monthly_forecast: Decimal = Field(ge=0)
    end_date: date

@app.get('/')
def home():
    return {'project': 'OpenHealthContracts', 'docs': '/docs'}

@app.post('/assess')
def assess(contract: Contract):
    balance = contract.budget - contract.committed
    utilization = contract.committed / contract.budget * 100
    status = 'overrun' if utilization > 100 else 'exhausted' if utilization == 100 else 'critical' if utilization >= 90 else 'warning' if utilization >= 80 else 'normal'
    days = (contract.end_date - date.today()).days
    return {'balance': balance, 'utilization_percent': utilization, 'status': status, 'days_to_expiry': days, 'renewal_alert': days <= 120, 'months_to_exhaustion': max(balance, Decimal(0)) / contract.monthly_forecast if contract.monthly_forecast else None}
