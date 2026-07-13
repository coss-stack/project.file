
import boto3

sns = boto3.client('sns')

TOPIC_ARN = "arn:aws:sns:eu-north-1:<YOUR_AWS_ACCOUNT_ID>:EmployeeNotificationTopic"

def lambda_handler(event, context):

    response = sns.publish(
        TopicArn=TOPIC_ARN,
        Subject="Employee Alert",
        Message="New Employee Registered Successfully"
    )

    return {
        "statusCode": 200,
        "body": response["MessageId"]
    }
