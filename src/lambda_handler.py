import json
import boto3
import logging
from typing import Any, Dict

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    AWS Lambda handler function.
    
    Args:
        event: Lambda event data
        context: Lambda context object
        
    Returns:
        Response object with status code and body
    """
    try:
        logger.info(f"Received event: {json.dumps(event)}")
        
        # Your handler logic here
        response = {
            "statusCode": 200,
            "body": json.dumps({
                "message": "Hello from PLP Verifier Worker!",
                "event": event
            })
        }
        
        return response
        
    except Exception as e:
        logger.error(f"Error processing event: {str(e)}")
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": "Internal server error",
                "message": str(e)
            })
        }
