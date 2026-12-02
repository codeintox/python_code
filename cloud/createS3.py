import boto3

client = boto3.client('s3')
buck_nm = 'my-buck-105666'
my_buck = client.create_bucket(Bucket=buck_nm)
print(f'Bucket Created Successfully : {my_buck['Location']}')