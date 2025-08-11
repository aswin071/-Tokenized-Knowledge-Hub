from fastapi import APIRouter
from app.services.blockchain import purchase_content

router = APIRouter()

@router.post("/{content_id}")
def buy_content(content_id: int, buyer_address: str, private_key: str):
    tx_hash = purchase_content(buyer_address, private_key, content_id)
    # Save purchase record in DB
    return {"tx_hash": tx_hash}
