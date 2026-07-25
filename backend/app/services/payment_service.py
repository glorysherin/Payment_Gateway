from app.schemas.payment_request import PaymentRequest

class PaymentService:
    def create_payment(self, request: PaymentRequest):
        return {
            "message": "Payment created successfully",
        }