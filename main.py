from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BillInput(BaseModel):
    document: str

@app.post("/extract-bill-data")
def extract_bill_data(data: BillInput):
    # Dummy JSON to verify Render is working
    return {
        "status": "API working successfully",
        "received_document_url": data.document,
        "sample_output": {
            "line_items": [
                {
                    "item_description": "Sample Item",
                    "quantity": 1,
                    "unit_price": 100,
                    "amount": 100
                }
            ],
            "sub_total": 100,
            "final_total": 100,
            "calculated_total_from_items": 100
        }
    }
