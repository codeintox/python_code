import boto3

client = boto3.client('iam')
#open management console
aws_management_console = boto3.session.Session()

#open iam console
iam_console = aws_management_console.client(service_name="iam")

print(iam_console)


#user = client.list_users
#print(user)