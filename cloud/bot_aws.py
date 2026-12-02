import boto3 

client = boto3.client('s3')

#create S3 bucket
response = client.create_bucket(
   Bucket='some-aws-buck-105',
)

##fetch acl data from bucket
# response = client.get_bucket_acl(
    # Bucket='string',
    # ExpectedBucketOwner='string'
# )