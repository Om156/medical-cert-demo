from fastapi import APIRouter
from fastapi.responses import FileResponse
from app.services import storage, certificate

router = APIRouter()

@router.get("/list")
async def list_requests():
    return storage.get_all()

@router.get("/approve/{cert_id}")
async def approve(cert_id: str):
    data = storage.get_request(cert_id)
    if not data:
        return {"error": "Not found"}
    pdf_path = certificate.generate_certificate(data)
    storage.approve_request(cert_id, pdf_path)
    return FileResponse(pdf_path, media_type="application/pdf", filename="certificate.pdf")
