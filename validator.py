import json

REQUIRED_FIELDS = ["input", "output", "status"]

def validate_record(record):
    missing = [f for f in REQUIRED_FIELDS if f not in record]

    if missing:
        return {"valid": False, "missing_fields": missing}

    return {"valid": True, "missing_fields": []}

if __name__ == "__main__":
    sample = {
        "input": "example",
        "output": "validated",
        "status": "success"
    }

    print(json.dumps(validate_record(sample), indent=2))
