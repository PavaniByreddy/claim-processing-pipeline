# Segregator Agent (mock AI)
def segregator_agent(pages):
    classification = {
        "identity_document": [],
        "discharge_summary": [],
        "itemized_bill": [],
        "other": []
    }

    for page in pages:
        text = page["text"].lower()
        if "aadhaar" in text or "policy" in text:
            classification["identity_document"].append(page)
        elif "discharge" in text:
            classification["discharge_summary"].append(page)
        elif "total" in text or "amount" in text:
            classification["itemized_bill"].append(page)
        else:
            classification["other"].append(page)

    return classification


def id_agent(pages):
    return {
        "patient_name": "Mock Name",
        "dob": "1998-01-01",
        "policy_number": "POL123456"
    }


def discharge_agent(pages):
    return {
        "diagnosis": "Mock Diagnosis",
        "admission_date": "2025-01-01",
        "discharge_date": "2025-01-05",
        "physician": "Dr. Mock"
    }


def bill_agent(pages):
    return {
        "items": [
            {"name": "Consultation", "cost": 500},
            {"name": "Medicine", "cost": 1500}
        ],
        "total_amount": 2000
    }
