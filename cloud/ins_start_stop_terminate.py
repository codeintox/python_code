import boto3

client = boto3.client('ec2')
response = client.start_instances(
    InstanceIds = ["i-0b7fb013c8d152567"]
)

