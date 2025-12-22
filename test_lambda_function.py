"""
Unit tests for the Lambda function.
"""
import json
import unittest
from unittest.mock import MagicMock, patch

from lambda_function import lambda_handler, process_verification, process_verification_record


class TestLambdaHandler(unittest.TestCase):
    """Test cases for the main Lambda handler."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.context = MagicMock()
        self.context.function_name = 'test-function'
        self.context.aws_request_id = 'test-request-id'
    
    def test_api_gateway_event(self):
        """Test handling of API Gateway event."""
        event = {
            'body': json.dumps({
                'inmate_id': 'INM12345'
            }),
            'headers': {
                'Content-Type': 'application/json'
            }
        }
        
        response = lambda_handler(event, self.context)
        
        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertEqual(body['message'], 'Verification processed successfully')
        self.assertIn('result', body)
        self.assertEqual(body['result']['inmate_id'], 'INM12345')
    
    def test_direct_invocation(self):
        """Test direct invocation with event data."""
        event = {
            'inmate_id': 'INM67890'
        }
        
        response = lambda_handler(event, self.context)
        
        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertIn('result', body)
        self.assertEqual(body['result']['inmate_id'], 'INM67890')
    
    def test_sqs_event(self):
        """Test handling of SQS event with multiple records."""
        event = {
            'Records': [
                {
                    'body': json.dumps({
                        'inmate_id': 'INM11111'
                    })
                },
                {
                    'body': json.dumps({
                        'inmate_id': 'INM22222'
                    })
                }
            ]
        }
        
        response = lambda_handler(event, self.context)
        
        self.assertEqual(response['statusCode'], 200)
        body = json.loads(response['body'])
        self.assertEqual(body['message'], 'Records processed successfully')
        self.assertEqual(len(body['results']), 2)
    
    def test_missing_required_field(self):
        """Test error handling for missing required fields."""
        event = {
            'body': json.dumps({
                'some_field': 'value'
            })
        }
        
        response = lambda_handler(event, self.context)
        
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertIn('error', body)
        self.assertIn('Missing required field', body['message'])
    
    def test_invalid_json(self):
        """Test error handling for invalid JSON."""
        event = {
            'body': 'invalid json {'
        }
        
        response = lambda_handler(event, self.context)
        
        # Invalid JSON is treated as a validation error (400)
        self.assertEqual(response['statusCode'], 400)
        body = json.loads(response['body'])
        self.assertIn('error', body)


class TestProcessVerification(unittest.TestCase):
    """Test cases for the process_verification function."""
    
    def test_valid_verification(self):
        """Test processing of valid verification data."""
        data = {
            'inmate_id': 'INM12345'
        }
        
        result = process_verification(data)
        
        self.assertEqual(result['inmate_id'], 'INM12345')
        self.assertEqual(result['status'], 'pending')
        self.assertIn('message', result)
    
    def test_missing_inmate_id(self):
        """Test error for missing inmate_id."""
        data = {}
        
        with self.assertRaises(ValueError) as context:
            process_verification(data)
        
        self.assertIn('Missing required field: inmate_id', str(context.exception))


class TestProcessVerificationRecord(unittest.TestCase):
    """Test cases for the process_verification_record function."""
    
    def test_sqs_record(self):
        """Test processing of SQS record."""
        record = {
            'body': json.dumps({
                'inmate_id': 'INM12345'
            })
        }
        
        result = process_verification_record(record)
        
        self.assertTrue(result['success'])
        self.assertIn('result', result)
        self.assertEqual(result['result']['inmate_id'], 'INM12345')
    
    def test_sns_record(self):
        """Test processing of SNS record."""
        record = {
            'Sns': {
                'Message': json.dumps({
                    'inmate_id': 'INM67890'
                })
            }
        }
        
        result = process_verification_record(record)
        
        self.assertTrue(result['success'])
        self.assertIn('result', result)
        self.assertEqual(result['result']['inmate_id'], 'INM67890')
    
    def test_invalid_record(self):
        """Test error handling for invalid record."""
        record = {
            'body': json.dumps({
                'some_field': 'value'
            })
        }
        
        result = process_verification_record(record)
        
        self.assertFalse(result['success'])
        self.assertIn('error', result)


if __name__ == '__main__':
    unittest.main()
