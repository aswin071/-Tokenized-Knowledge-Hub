from fastapi import FastAPI
from app.routes import auth, content, purchase

app = FastAPI(title="Tokenized Knowledge Hub Backend")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(content.router, prefix="/content", tags=["Content"])
app.include_router(purchase.router, prefix="/purchase", tags=["Purchase"])
