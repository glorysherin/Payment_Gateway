from fastapi import APIRouter
from app.schemas.payment_request import PaymentRequest
from app.services.payment_service import PaymentService

router = APIRouter()

# create a payment service instance because our payment service class is not a singleton, we need to create an instance of it to use it in our endpoint
# also declare the service instance outside the endpoint function so that it is not created every time the endpoint is called
service = PaymentService()
# create a payment request endpoint
@router.post("/payments")
def create_payment(request: PaymentRequest):
    # # when you create the instance here, it will be created every time the endpoint is called, which is not efficient. So we create the instance outside the endpoint function and use it here.
    # service = PaymentService()
    return service.create_payment(request)

