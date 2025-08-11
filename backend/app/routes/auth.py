from fastapi import APIRouter, HTTPException
from eth_account.messages import encode_defunct
from web3 import Web3
import os

router = APIRouter()

@router.post("/login")
def wallet_login(address: str, signature: str, nonce: str):
    message = encode_defunct(text=f"Login nonce: {nonce}")
    recovered = Web3().eth.account.recover_message(message, signature=signature)
    if recovered.lower() != address.lower():
        raise HTTPException(status_code=401, detail="Invalid signature")
    # Here you would create a JWT token and store user in DB if new
    return {"message": "Wallet verified", "address": address}
