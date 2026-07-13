# Real-Time Notification System using AWS SNS

## Project Overview

This project demonstrates a real-time notification system built using Amazon Simple Notification Service (SNS). It publishes notifications to an SNS topic and delivers email alerts to subscribed users. Notifications can be sent using both a Python application (Boto3) and an AWS Lambda function.

## Architecture

```
Python Script / AWS Lambda
           │
           ▼
      Amazon SNS Topic
           │
           ▼
     Email Subscription
           │
           ▼
      Email Notification
```

## AWS Services Used

* Amazon SNS
* AWS Lambda
* Amazon CloudWatch
* IAM
* Amazon EC2

## Technologies

* Python 3
* Boto3
* AWS CLI

## Project Workflow

1. Create an Amazon SNS topic.
2. Subscribe an email endpoint to the SNS topic.
3. Confirm the email subscription.
4. Configure AWS CLI on the EC2 instance.
5. Publish notifications using Python (Boto3).
6. Create an AWS Lambda function.
7. Integrate Lambda with Amazon SNS.
8. Invoke the Lambda function to publish notifications.
9. Receive email notifications.
10. Monitor notifications using Amazon CloudWatch.

## Files

* **sns-publish.py** – Publishes messages to Amazon SNS using Python.
* **lambda_function.py** – AWS Lambda function that publishes notifications to Amazon SNS.
* **requirements.txt** – Python dependency list.

## How to Run

Install the required package:

```bash
pip install boto3
```

Run the Python script:

```bash
python sns-publish.py
```

## Sample Notification

**Subject**

```
Employee Alert
```

**Message**

```
New Employee Registered Successfully
```

## Expected Output

* SNS publishes the notification.
* Email is delivered to the subscribed recipient.
* CloudWatch records the notification metrics.

## Learning Outcomes

* Creating and managing Amazon SNS topics
* Configuring email subscriptions
* Publishing notifications using Python (Boto3)
* Integrating AWS Lambda with Amazon SNS
* Monitoring SNS using Amazon CloudWatch
* Managing AWS IAM permissions

#*# Author#*#

------**Motapothula Jyothi**-------
