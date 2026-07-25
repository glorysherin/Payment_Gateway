from decimal import Decimal

from pydantic import BaseModel, Field

class PaymentRequest(BaseModel):
    customer_id: str 
    amount: Decimal = Field(gt = 0, decimal_places = 2)
    payment_token: str

