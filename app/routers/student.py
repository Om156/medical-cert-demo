from fastapi import APIRouter, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import uuid
from app.services import storage

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/request", response_class=HTMLResponse)
async def request_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

@router.post("/request")
async def submit_form(
    request: Request,
    name: str = Form(...),
    symptoms: str = Form(...),
    days_required: int = Form(...)
):
    cert_id = str(uuid.uuid4())
    storage.add_request(cert_id, name, symptoms, days_required)
    return RedirectResponse(url=f"/verify/{cert_id}", status_code=302)
