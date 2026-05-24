import boto3
from aws_config import *

TOPIC_ARN="arn:aws:sns:us-east-1:066283878528:CPU-Alert-Topic"

sns=boto3.client(
    'sns',
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=REGION
)

def send_alert(cpu):

    sns.publish(
        TopicArn=TOPIC_ARN,
        Subject='CPU Alert',
        Message=f'CPU utilization reached {cpu}%'
    )