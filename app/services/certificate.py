from xhtml2pdf import pisa
from pathlib import Path
from datetime import datetime

def generate_pdf(html_content: str, output_path: str):
    with open(output_path, "wb") as f:
        pisa.CreatePDF(html_content, dest=f)

def create_certificate(
    student_name: str,
    symptoms: str,
    doctor_name: str,
    age: str = "___",
    sex: str = "___",
    address: str = "___",
    diagnosis: str = "___",
    recommendation: str = "___",
    license_no: str = "123456"
):
    output_dir = Path("app/output")
    output_dir.mkdir(exist_ok=True)

    today = datetime.now().strftime("%d-%m-%Y")

    certificate_html = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .certificate {{ border: 2px solid black; padding: 30px; }}
            .header {{ display: flex; justify-content: space-between; align-items: center; }}
            .header img {{ width: 80px; }}
            h1 {{ text-align: center; text-decoration: underline; }}
            .content {{ margin-top: 30px; line-height: 1.6; font-size: 14px; }}
            .signature {{ text-align: right; margin-top: 60px; }}
            .signature img {{ width: 150px; }}
            .footer {{ margin-top: 20px; font-size: 12px; }}
        </style>
    </head>
    <body>
        <div class="certificate">
            <div class="header">
                <div>
                    <img src="app/static/images/logo.png" alt="Logo">
                </div>
                <div>
                    <h2>Health Clinic</h2>
                </div>
                <div>
                    DATE: {today}
                </div>
            </div>
            
            <h1>MEDICAL CERTIFICATE</h1>
            
            <div class="content">
                <p>This is to certify that Mr./Mrs. <strong>{student_name}</strong>, 
                Age / Sex: <strong>{age} / {sex}</strong>, of <strong>{address}</strong> 
                has been seen and examined on <strong>{today}</strong> and was diagnosed to have 
                <strong>{diagnosis}</strong>.</p>

                <p>I therefore recommend <strong>{recommendation}</strong>.</p>

                <p>This certificate is being issued upon the request of the above-mentioned
                name for whatever purpose it may serve (excluding legal matters).</p>
            </div>

            <div class="signature">
                <img src="app/static/images/signature-demo.png"><br>
                <strong>MEDICAL CONSULTANT / PHYSICIAN</strong><br>
                License No: {license_no}
            </div>
        </div>
    </body>
    </html>
    """

    output_file = output_dir / f"{student_name.replace(' ', '_')}_certificate.pdf"
    generate_pdf(certificate_html, str(output_file))
    return str(output_file)
