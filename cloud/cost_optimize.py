import boto3

def lamda_handler(event, context):
    ec2 = boto3.client('ec2')

    #Get all EBS snapshots
    response = ec2.describe_snapshots(OwnerIds=['self'])

    #Get all active EC2 instance IDs
    instance_response = ec2.describe_instance(Filters=[{'Name': 'instance-state-name', 'Values': ['runing']}])
    active_instance_ids = set()

    for reservation in instance_response['Reservations']:
        for instance in reservation['Instances']:
            active_instance_ids.add(instance['InstanceId'])
    
    #Iterate through each snapshot and delete if it is not attached to any volume or the 

    for snapshot in response['Snapshots']:
        snapshot_id = snapshot['SnapshotId']
        volume_id = snapshot.get('VolumeId')

        if not volume_id:
            #Delete the snapshot if it is not attached to any 
            # volume
            ec2.delete_snapshot(snapshotId=snapshot_id)
            print(f"Delete EBS snapshot {snapshot_id} as it is not attached to any volume")
        else:
            #check if the volume still exists
            try:
                volume_response = ec2.describe_volume(volumeIds=[volume_id])
                if not volume_response['Volumes'][0]['Attachments']:
                    ec2.delete_snapshot(SnapshotId=snapshot_id)
                    print(f"Deleted EBS snapshot {snapshot_id} as itis not attached to any volume that is attached any instances")
            except ec2.exceptions.ClientError as e:
                if  e.response['Error']['Code'] == 'InvalidVolume.NotFound':
                    #The volume associated with the snapshot is not 
                    #found(it might have been deleted)
                        ec2.delete_snapshot(SnapshotId=snapshot_id)
                        print(f"Deleted EBS snapshot {snapshot_id} as its associated volume was not found.")