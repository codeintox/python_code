import boto3

client = boto3.client('s3')
res = client.delete_bucket(
    Bucket = 'my-buck-105666'
)