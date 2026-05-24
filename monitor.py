import boto3
from datetime import datetime,timedelta
from aws_config import *

cloudwatch = boto3.client(

    'cloudwatch',

    aws_access_key_id=AWS_ACCESS_KEY,

    aws_secret_access_key=AWS_SECRET_KEY,

    region_name=REGION
)

INSTANCE_ID="ami-0236922087fa98b6e"


def get_metric(metric_name):

    try:

        response=cloudwatch.get_metric_statistics(

            Namespace='AWS/EC2',

            MetricName=metric_name,

            Dimensions=[
                {
                    'Name':'InstanceId',
                    'Value':INSTANCE_ID
                }
            ],

            StartTime=datetime.utcnow()-timedelta(minutes=10),

            EndTime=datetime.utcnow(),

            Period=300,

            Statistics=['Average']
        )

        data=response['Datapoints']

        if data:

            return round(data[-1]['Average'],2)

        return 0

    except Exception as e:

        print("Error:",e)

        return 0


def get_all_metrics():

    return {

        "cpu":get_metric("CPUUtilization"),

        "networkin":get_metric("NetworkIn"),

        "networkout":get_metric("NetworkOut")
    }