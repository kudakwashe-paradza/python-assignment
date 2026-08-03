from fastapi import FastAPI
from database import engine, Base
import apps.models 


from apps.routers import (
    category_router,
    customer_router,
    payment_router,
    product_router,
    receipt_router,
    sale_router,
    sale_item_router,
    supplier_router,
    user_router,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Point of Sale (POS) API",
    description="Complete 3-tier RESTful CRUD API powered by FastAPI, SQLite, and SQLAlchemy.",
    version="1.0.0",
)

app.include_router(category_router)
app.include_router(customer_router)
app.include_router(payment_router)
app.include_router(product_router)
app.include_router(receipt_router)
app.include_router(sale_router)
app.include_router(sale_item_router)
app.include_router(supplier_router)
app.include_router(user_router)

@app.get("/", tags=["Health Check"])
def root_health_check():
    return {"status": "online", "message": "POS System API is running successfully."}