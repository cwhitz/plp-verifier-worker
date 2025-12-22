"""
AWS Lambda handler for inmate verification worker.

This function processes inmate verification requests.
"""
import json
import logging
from typing import Any, Dict

# Configure logging
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """
    Main Lambda handler function for inmate verification.
    
    Args:
        event: Lambda event object containing the request data
        context: Lambda context object
        
    Returns:
        Response dictionary with statusCode and body
    """
    logger.info("Processing inmate verification request")
    # Log only metadata, not full event which may contain sensitive data
    event_metadata = {
        'source': event.get('eventSource') or event.get('requestContext', {}).get('stage', 'direct'),
        'record_count': len(event.get('Records', [])) if 'Records' in event else 1
    }
    logger.info(f"Event metadata: {json.dumps(event_metadata)}")
    
    try:
        # Extract request data
        # Handle different event sources (API Gateway, SQS, SNS, etc.)
        if 'body' in event:
            # API Gateway event
            body = json.loads(event['body']) if isinstance(event['body'], str) else event['body']
        elif 'Records' in event:
            # SQS/SNS event
            logger.info(f"Processing {len(event['Records'])} records")
            results = []
            for record in event['Records']:
                result = process_verification_record(record)
                results.append(result)
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'message': 'Records processed successfully',
                    'results': results
                })
            }
        else:
            # Direct invocation
            body = event
        
        # Process the verification request
        result = process_verification(body)
        
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                'message': 'Verification processed successfully',
                'result': result
            })
        }
        
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        return {
            'statusCode': 400,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'error': 'Invalid request',
                'message': str(e)
            })
        }
    except Exception as e:
        logger.error(f"Error processing verification: {str(e)}", exc_info=True)
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'error': 'Internal server error',
                'message': 'An error occurred processing the verification request'
            })
        }


def process_verification(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process an inmate verification request.
    
    Args:
        data: Dictionary containing verification data
        
    Returns:
        Dictionary with verification results
    """
    logger.info("Processing verification data")
    
    # Validate required fields
    required_fields = ['inmate_id']
    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
    
    inmate_id = data.get('inmate_id')
    
    # Placeholder for verification logic
    # TODO: Implement actual verification logic
    logger.info(f"Verifying inmate: {inmate_id}")
    
    return {
        'inmate_id': inmate_id,
        'status': 'pending',
        'message': 'Verification initiated'
    }


def process_verification_record(record: Dict[str, Any]) -> Dict[str, Any]:
    """
    Process a single record from an event source (SQS/SNS).
    
    Args:
        record: Individual record from the event
        
    Returns:
        Dictionary with processing result
    """
    try:
        # Extract message body based on source
        if 'Sns' in record:
            message = json.loads(record['Sns']['Message'])
        elif 'body' in record:
            message = json.loads(record['body'])
        else:
            message = record
        
        result = process_verification(message)
        return {
            'success': True,
            'result': result
        }
    except Exception as e:
        logger.error(f"Error processing record: {str(e)}")
        return {
            'success': False,
            'error': str(e)
        }
