import json
import pytest
from src.lambda_handler import handler


class TestLambdaHandler:
    """Test cases for Lambda handler function."""
    
    def test_handler_success(self):
        """Test successful handler invocation."""
        event = {
            "body": json.dumps({"key": "value"})
        }
        context = None
        
        response = handler(event, context)
        
        assert response["statusCode"] == 200
        body = json.loads(response["body"])
        assert "message" in body
        
    def test_handler_with_empty_event(self):
        """Test handler with empty event."""
        event = {}
        context = None
        
        response = handler(event, context)
        
        assert response["statusCode"] == 200
        assert "body" in response
