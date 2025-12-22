import json
from src.lambda_handler import handler

if __name__ == "__main__":
    # Local testing
    event = {
        "body": json.dumps({"test": "data"})
    }
    result = handler(event, None)
    print(json.dumps(result, indent=2))