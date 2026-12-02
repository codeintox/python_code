import boto3
from pprint import pprint 
client = boto3.client('ec2', region_name='us-east-1')

instande_data = client.describe_instances()['Reservations']

for user in instande_data:
    for id in user['Instances']:
        print(id['InstanceId'])
