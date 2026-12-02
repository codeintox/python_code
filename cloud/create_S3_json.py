import boto3
from fastapi import FastAPI

client = boto3.client('s3')

res = client.list_buckets()

app = FastAPI(title="System Metric Api")

print("Existing Bucket")

@app.get("/aws/s3")
def bucket_list():
    Bucket_List = []
    for bucket in res['Buckets']:
        Bucket_List.append(bucket)
    return Bucket_List

bucket_list()