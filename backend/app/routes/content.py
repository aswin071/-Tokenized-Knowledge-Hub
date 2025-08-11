from fastapi import APIRouter, UploadFile
from app.services.ipfs import upload_to_ipfs
import shutil
from fastapi import HTTPException
from app.services.blockchain import contract
router = APIRouter()

@router.post("/create")
async def create_content(file: UploadFile, title: str, price: float):
    temp_path = f"/tmp/{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    ipfs_hash = upload_to_ipfs(temp_path)
    # Save metadata (title, price, ipfs_hash) in DB here
    return {"title": title, "price": price, "ipfs_hash": ipfs_hash}




@router.get("/{content_id}")
def get_content(content_id: int, user_address: str):
    has_access = contract.functions.checkAccess(user_address, content_id).call()
    if not has_access:
        raise HTTPException(status_code=403, detail="No access")
    # Fetch IPFS hash from DB and return content
    return {"ipfs_hash": "Qm123..."}
