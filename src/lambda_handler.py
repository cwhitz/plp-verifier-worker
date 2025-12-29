import json
import logging
from typing import Any, Dict

from workflow.workflow import iv_verifier_workflow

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

        verification_response = iv_verifier_workflow.invoke(
            {"img_url": event.get("img_url"), "user_input": event.get("user_input")}
        )

        # Your handler logic here
        response = {
            "statusCode": 200,
            "body": json.dumps({"message": verification_response, "event": event}),
        }

        return response

    except Exception as e:
        logger.error(f"Error processing event: {str(e)}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Internal server error", "message": str(e)}),
        }
