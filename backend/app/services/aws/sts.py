
import boto3

from botocore.exceptions import BotoCoreError, ClientError

from app.core.config import settings


# AWS region permitted by the organization's regional policy
STS_REGION = "us-east-1"


def get_aws_identity():
    """Verify the platform AWS account identity."""

    try:
        platform_session = boto3.Session(
            profile_name=settings.AWS_PROFILE
        )

        sts_client = platform_session.client(
            "sts",
            region_name=STS_REGION
        )

        response = sts_client.get_caller_identity()

        return {
            "connected": True,
            "account_id": response["Account"],
            "arn": response["Arn"],
            "user_id": response["UserId"]
        }

    except (BotoCoreError, ClientError) as error:
        raise RuntimeError(
            "Unable to verify AWS identity."
        ) from error


def assume_customer_role():
    """Assume the customer IAM role using temporary credentials."""

    try:
        # Authenticate with the CloudOps platform account
        platform_session = boto3.Session(
            profile_name=settings.AWS_PROFILE
        )

        # Create STS client in an organization-approved region
        sts_client = platform_session.client(
            "sts",
            region_name=STS_REGION
        )

        # Assume the customer IAM role
        response = sts_client.assume_role(
            RoleArn=settings.AWS_ROLE_ARN,
            RoleSessionName="CloudOpsAutopilotSession",
            ExternalId=settings.AWS_EXTERNAL_ID
        )

        credentials = response["Credentials"]

        # Create a temporary customer AWS session
        customer_session = boto3.Session(
            aws_access_key_id=credentials["AccessKeyId"],
            aws_secret_access_key=credentials["SecretAccessKey"],
            aws_session_token=credentials["SessionToken"]
        )

        # Verify the assumed customer identity
        customer_sts = customer_session.client(
            "sts",
            region_name=STS_REGION
        )

        identity = customer_sts.get_caller_identity()

        return {
            "connected": True,
            "account_id": identity["Account"],
            "arn": identity["Arn"],
            "user_id": identity["UserId"]
        }

    except (BotoCoreError, ClientError) as error:
        raise RuntimeError(
            "Unable to assume customer AWS role."
        ) from error
