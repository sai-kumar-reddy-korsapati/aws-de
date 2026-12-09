from lib import *

G = "Core Python"

L("t-boto3", G, "boto3 essentials for Python rounds", f"""
<p class="lede">AWS data-engineering Python rounds often slip in boto3: listing S3 with pagination, reading objects, error handling and retries. These examples ran against a mocked S3 (moto), so the outputs are real; in the browser runner they won't work because boto3 isn't available there.</p>
{code('''
import os, json, boto3
from moto import mock_aws
os.environ.update(AWS_ACCESS_KEY_ID="test", AWS_SECRET_ACCESS_KEY="test", AWS_DEFAULT_REGION="ap-south-1")
mock = mock_aws(); mock.start()            # fake AWS for this example

s3 = boto3.client("s3")                    # low-level client: maps 1:1 to the API
s3.create_bucket(Bucket="raw-data", CreateBucketConfiguration={"LocationConstraint": "ap-south-1"})
for i in range(1, 1206):
    s3.put_object(Bucket="raw-data", Key=f"orders/dt=2026-12-09/part-{i:04d}.json",
                  Body=json.dumps({"id": i, "amt": i % 7}).encode())
resp = s3.list_objects_v2(Bucket="raw-data", Prefix="orders/")
print(resp["KeyCount"], resp["IsTruncated"])          # one call returns at most 1000 keys
''', "Client, put_object, and the 1000-key limit")}
{code('''
paginator = s3.get_paginator("list_objects_v2")
keys = [o["Key"] for page in paginator.paginate(Bucket="raw-data", Prefix="orders/")
        for o in page.get("Contents", [])]
print(len(keys), keys[0])
total_size = sum(o["Size"] for page in paginator.paginate(Bucket="raw-data") for o in page.get("Contents", []))
print(total_size > 0)
''', "Paginators: always use them for listing")}
{code('''
body = s3.get_object(Bucket="raw-data", Key=keys[0])["Body"]      # a StreamingBody
print(json.loads(body.read()))
obj = s3.get_object(Bucket="raw-data", Key=keys[1])["Body"]
for line in obj.iter_lines():                                     # stream big objects line by line
    print(line.decode())
''', "Reading objects")}
{code('''
from botocore.exceptions import ClientError
try:
    s3.get_object(Bucket="raw-data", Key="missing.json")
except ClientError as e:
    print(e.response["Error"]["Code"], e.response["ResponseMetadata"]["HTTPStatusCode"])
try:
    s3.head_object(Bucket="raw-data", Key="missing.json")
except ClientError as e:
    print("head_object:", e.response["Error"]["Code"])
''', "Errors are ClientError with a code")}
{code('''
from botocore.config import Config
cfg = Config(retries={"max_attempts": 10, "mode": "adaptive"}, connect_timeout=5, read_timeout=60,
             max_pool_connections=50)
s3_tuned = boto3.client("s3", config=cfg)
print(s3_tuned.meta.config.retries)
mock.stop()
''', "Retries, timeouts and connection pool")}
{table([["Topic", "What to say"],
["client vs resource", "Client is the low-level, complete API and what AWS recommends; resource is an older object-oriented layer that gets no new features."],
["Session", "Holds credentials and region. Clients are thread-safe; sessions are not, so create one client and share it, or one session per thread."],
["Credentials", "Never hard-code. In Glue/Lambda/ECS the IAM role provides them automatically; locally use profiles or SSO."],
["Retries", "boto3 retries throttling and 5xx errors itself (standard or adaptive mode); configure max_attempts instead of writing your own loop for AWS calls."],
["Large uploads", "<code>s3.upload_file</code> uses multipart upload and threads automatically (TransferConfig tunes it)."],
["Lambda", "Create clients outside the handler so warm invocations reuse connections."]])}
{say("“I use boto3 clients, always with paginators for list calls because a single call returns at most 1000 keys, stream object bodies instead of reading huge ones into memory, catch ClientError and branch on the error code, and tune retries and timeouts with botocore Config. In tests I mock AWS with moto or the botocore Stubber.”")}
""")
