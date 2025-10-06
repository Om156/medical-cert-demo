from pydantic import BaseModel

class CertificateRequest(BaseModel):
    name: str
    symptoms: str
    days_required: int

class CertificateData(BaseModel):
    id: str
    name: str
    symptoms: str
    days_required: int
    approved: bool
