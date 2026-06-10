import json
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('cloud-resume-counter')

def lambda_handler(event, context):
    try:
        # Atomic increment: Updates the count by 1 and returns the new value
        response = table.update_item(
            Key={'id': 'visitors'},
            UpdateExpression='SET #c = #c + :val',
            ExpressionAttributeNames={'#c': 'count'},
            ExpressionAttributeValues={':val': 1},
            ReturnValues='UPDATED_NEW'
        )
        
        # Extract the new count value safely
        new_count = int(response['Attributes']['count'])
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*', # Critical for website access
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'GET'
            },
            'body': json.dumps({'count': new_count})
        }
    except Exception as e:
        print(e)
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Internal Server Error'})
        }
