import boto3
import json
import logging
logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)
from pprint import pprint
try:
    s3 = boto3.client('s3',region_name='us-east-9')
    response = s3.list_buckets()
except ClientError as e:
    # AWS rejected the request (permissions, bad params, throttling, etc.)
    log.error(f"AWS error: {e.response['Error']['Code']} - {e.response['Error']['Message']}")
    raise
# print(response,indent=2)
# print(json.dumps(response,indent=2))
# print(json.dumps(data, indent=4))
# pprint(response)
# print("only bucket key\n\n\n")

# pprint(response['Buckets'])


for bucket in response['Buckets']:
    if bucket['Name'] == "bucket-dkrish194":
        pprint(bucket)
