"""
Unit tests for lambda_function.py
"""

import json
import pytest
from lambda_function import lambda_handler, process_verification


class TestLambdaHandler:
    """Test cases for the Lambda handler function."""
    
    def test_lambda_handler_success(self):
        """Test successful Lambda invocation."""
        event = {
            'body': json.dumps({
                'inmate_id': '12345',
                'first_name': 'John',
                'last_name': 'Doe'
            }),
            'httpMethod': 'POST',
            'headers': {'Content-Type': 'application/json'}
        }
        context = {}
        
        response = lambda_handler(event, context)
        
        assert response['statusCode'] == 200
        assert 'body' in response
        body = json.loads(response['body'])
        assert 'message' in body
        assert 'result' in body
        
    def test_lambda_handler_with_dict_body(self):
        """Test Lambda handler with dict body."""
        event = {
            'body': {
                'inmate_id': '12345',
                'first_name': 'John',
                'last_name': 'Doe'
            },
            'httpMethod': 'POST'
        }
        context = {}
        
        response = lambda_handler(event, context)
        
        assert response['statusCode'] == 200
        
    def test_lambda_handler_empty_event(self):
        """Test Lambda handler with empty event."""
        event = {}
        context = {}
        
        response = lambda_handler(event, context)
        
        assert response['statusCode'] == 200
        
    def test_lambda_handler_exception(self, monkeypatch):
        """Test Lambda handler exception handling."""
        def mock_process_verification(data):
            raise ValueError("Test error")
        
        monkeypatch.setattr('lambda_function.process_verification', mock_process_verification)
        
        event = {
            'body': json.dumps({'test': 'data'}),
            'httpMethod': 'POST'
        }
        context = {}
        
        response = lambda_handler(event, context)
        
        assert response['statusCode'] == 500
        body = json.loads(response['body'])
        assert 'error' in body


class TestProcessVerification:
    """Test cases for the verification processing function."""
    
    def test_process_verification_returns_result(self):
        """Test that process_verification returns a valid result."""
        data = {
            'inmate_id': '12345',
            'first_name': 'John',
            'last_name': 'Doe'
        }
        
        result = process_verification(data)
        
        assert 'verified' in result
        assert 'timestamp' in result
        assert 'data' in result
        assert result['data'] == data
        
    def test_process_verification_empty_data(self):
        """Test process_verification with empty data."""
        data = {}
        
        result = process_verification(data)
        
        assert 'verified' in result
        assert result['data'] == data
