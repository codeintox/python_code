import boto3

client = boto3.client('s3')

#To upload file
upload_f = client.upload_file(
     "/home/linux/Downloads/resumelinux.pdf",
     "demo-python-buck",
     "resumelinux.pdf"
)