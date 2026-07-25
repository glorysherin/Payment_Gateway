from fastapi import FastAPI

# from app.schemas.payment_schema import paymentRequest
from app.routes.payment_routes import router

app = FastAPI()


app.include_router(router)


# @app.get("/")
# def home():
#     return {"message": "Welcome to CampPay API"}

# @app.post("/payments")
# def create_payment(payment: paymentRequest):
#     return {
#         "message": "Payment created successfully",
#         "payment": payment
#     }
     

# @app.get("/payments")
# def get_payments():
#     return {
#         "payments": []
#     }

# @app.get("/users")
# def get_users():
#     return {
#         "users": [
#             {
#             "id": 1,
#             "name": "Glory"
#             }
#         ]
#     }


# @app.get("/products")
# def get_products():
#     return {
#         "products":[
#             {
#                 "id": 1,
#                 "name": "iphone"
#              },
#              {
#                 "id": 2,
#                 "name": "samsung"
                 
#              }
#         ]
#     }