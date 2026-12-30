
import boto3

from botocore.exceptions import BotoCoreError, ClientError


def get_aws_identity():
    try:
        session = boto3.Session()
        sts_client = session.client("sts")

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

