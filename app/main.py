from fastapi import FastAPI, Response
from pydantic import BaseModel
from typing import Optional
import csv
import io
import json

app = FastAPI()

class ExportRequest(BaseModel):
    source: str
    format: str  # csv, json, xlsx
    filters: Optional[dict] = {}

@app.post("/export/contacts")
def export_contacts(req: ExportRequest):
    # Sample data
    data = [
        {"name": "John Doe", "email": "john@example.com", "company": "Acme"},
        {"name": "Jane Smith", "email": "jane@example.com", "company": "Corp"}
    ]
    
    if req.format == "csv":
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
        return Response(
            content=output.getvalue(),
            media_type="text/csv",
            headers={"Content-Disposition": "attachment; filename=contacts.csv"}
        )
    
    return {"format": req.format, "rows": len(data), "data": data}

@app.get("/export/formats")
def list_formats():
    return {"formats": ["csv", "json", "xlsx"]}