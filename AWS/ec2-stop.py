import boto3
from botocore.exceptions import ClientError
import pprint

try:
    ec2 = boto3.client('ec2',region_name='us-east-1')
    resp = ec2.describe_instances(Filters=[{'Name': "instance-state-name",'Values': ['Running']}])
    print("inside try after api call")
    if not resp:
        print("response is null {resp}")
    if resp:
        for reservation in resp['Reservations']:
            for instances in reservation['Instances']:
                for instance in instances['InstanceId']:
                    if instance:
                        pprint(instance)    
                    else:
                        print("no instances found")
    else:
        print("no response from AWS API call")                        
except ClientError as e:
    print(f"Client error: {e}")
except ExceptionGroup as eg:
    print(eg)
except BaseExceptionGroup as be:
    print(be)