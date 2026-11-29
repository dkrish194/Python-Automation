import boto3
from pprint import pprint
from botocore.exceptions import ClientError

# -- with paginator , basically when more than 1000 results per call Required
# def get_running_instances(region="ap-south-1"):
#     ec2 = boto3.client('ec2', region_name=region)
#     paginator = ec2.get_paginator('describe_instances')  # always paginate

#     running = []
#     for page in paginator.paginate(
#         Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
#     ):
#         for reservation in page['Reservations']:
#             for instance in reservation['Instances']:
#                 running.append(instance['InstanceId'])
#     return running

try:
    ec2 = boto3.client('ec2')
# resp = ec2.describe_instances(Filters=[{'Name': 'instance-state-name', 'Values': ['running']}])
    resp = ec2.describe_instances(Filters=[{'Name': 'instance-state-name','Values': ['running']}])
    for reservation in resp['Reservations']:
        for instance in reservation['Instances']:
            print(f"Instance data: \n\t\t")
            # pprint(instance,indent = 4)
            pprint(instance['Tags'])
            # if 'dev' in instance['Tags']:   #wrong
                # print(f"instance name: {instance['InstanceId']}, Instance Type: {instance['InstanceType']}")
        # print(f"after instance for loop to check how many instance in one reser ***\n\n\n")

except ClientError as e:
     print(f"exception: { e}")


