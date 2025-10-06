from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

from app.services.certificate import create_certificate
from app.services.storage import storage

app = FastAPI()

# Static + templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})


@app.post("/generate", response_class=FileResponse)
def generate_certificate(
    request: Request,
    name: str = Form(...),
    symptoms: str = Form(...),
):
    # Fixed demo doctor name
    doctor_name = "John Doe"
    pdf_path = create_certificate(name, symptoms, doctor_name)

    # Save to storage
    storage["certificates"][name] = pdf_path

    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=f"{name}_certificate.pdf",
    )
