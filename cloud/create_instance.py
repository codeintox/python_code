import boto3

client = boto3.client('ec2', region_name='us-east-1')

response = client.run_instances(
    ImageId='ami-08c46876c64a927b8',
    InstanceType='t2.micro',
    MinCount=2,
    MaxCount=2
)