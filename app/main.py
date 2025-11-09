from fastapi import FastAPI
from app.routers import users, items, loans, categories, locations, points_transactions

app = FastAPI(title="Object Library API")

app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(loans.router, prefix="/loans", tags=["loans"])
app.include_router(categories.router, prefix="/categories", tags=["categories"])
app.include_router(locations.router, prefix="/locations", tags=["locations"])
app.include_router(points_transactions.router, prefix="/points", tags=["points"])

@app.get("/")
def root():
    return {"message": "Welcome to Object Library API"}
