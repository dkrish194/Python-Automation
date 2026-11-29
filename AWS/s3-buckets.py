
import boto3

s3 = boto3.client('s3',region_name='us-east-1')

response = s3.list_buckets()
for  bucket in response['Buckets']:
    if bucket['Name'] == "sample-dkris194":
        print(bucket['Name'])

