import boto3

sns = boto3.client('sns', region_name='eu-north-1')

TOPIC_ARN = "arn:aws:sns:eu-north-1:<YOUR_AWS_ACCOUNT_ID>:EmployeeNotificationTopic"

response = sns.publish(
    TopicArn=TOPIC_ARN,
    Subject="Employee Alert",
    Message="New Employee Registered Successfully"
)

print(response)
