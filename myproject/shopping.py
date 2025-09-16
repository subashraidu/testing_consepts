from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import random

app = FastAPI(title="Sports Goods Payment Service")

# ---------- Models ----------
class CartItem(BaseModel):
    product_id: str
    product_name: str
    price: float
    quantity: int

class CheckoutRequest(BaseModel):
    user_id: str
    cart: list[CartItem]
    payment_method: str  # e.g. "credit_card", "upi", "paypal"
    card_number: str | None = None  # optional
    upi_id: str | None = None       # optional

class PaymentResponse(BaseModel):
    order_id: str
    status: str
    total_amount: float
    message: str


# ---------- Helpers ----------
def calculate_total(cart: list[CartItem]) -> float:
    return sum(item.price * item.quantity for item in cart)

def process_payment(method: str, amount: float) -> bool:
    """
    Fake payment processor: randomly succeeds/fails
    """
    print(f"Processing payment of {amount} using {method}")
    return random.choice([True, True, True, False])  # 75% success chance


# ---------- Routes ----------
@app.post("/checkout", response_model=PaymentResponse)
def checkout(req: CheckoutRequest):
    if not req.cart:
        raise HTTPException(status_code=400, detail="Cart is empty!")

    total = calculate_total(req.cart)
    order_id = str(uuid.uuid4())

    payment_success = process_payment(req.payment_method, total)

    if payment_success:
        return PaymentResponse(
            order_id=order_id,
            status="SUCCESS",
            total_amount=total,
            message="Payment processed successfully!"
        )
    else:
        return PaymentResponse(
            order_id=order_id,
            status="FAILED",
            total_amount=total,
            message="Payment failed. Please try another method."
        )
