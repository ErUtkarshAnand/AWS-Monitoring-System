import boto3
from aws_config import *

ec2 = boto3.client(
    'ec2',
    aws_access_key_id=AWS_ACCESS_KEY,
    aws_secret_access_key=AWS_SECRET_KEY,
    region_name=REGION
)

AMI_ID="ami-0236922087fa98b6e"

def scale(cpu):

    if cpu > 70:

        print("High CPU detected")

        print("Simulation: New EC2 instance would launch")

    elif cpu < 30:

        print("Low CPU detected")

        print("Simulation: Extra EC2 instance would terminate")