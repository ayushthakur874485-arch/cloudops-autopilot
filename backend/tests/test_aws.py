
from fastapi.testclient import TestClient

from app.main import app
from app.services.aws import sts

client = TestClient(app)


def test_aws_identity_success(monkeypatch):
    class FakeSTS:
        def get_caller_identity(self):
            return {
                "Account": "123456789012",
                "Arn": "arn:aws:iam::123456789012:user/test-user",
                "UserId": "TESTUSER123"
            }

    class FakeSession:
        def client(self, service_name):
            assert service_name == "sts"
            return FakeSTS()

    monkeypatch.setattr(sts.boto3, "Session", FakeSession)

    response = client.get("/aws/identity")

    assert response.status_code == 200
    assert response.json()["connected"] is True
    assert response.json()["account_id"] == "123456789012"


def test_aws_identity_failure(monkeypatch):
    class FakeSTS:
        def get_caller_identity(self):
            raise sts.ClientError(
                {
                    "Error": {
                        "Code": "AccessDenied",
                        "Message": "Access denied"
                    }
                },
                "GetCallerIdentity"
            )

    class FakeSession:
        def client(self, service_name):
            return FakeSTS()

    monkeypatch.setattr(sts.boto3, "Session", FakeSession)

    response = client.get("/aws/identity")

    assert response.status_code == 503
    assert response.json()["detail"] == "AWS identity verification failed."
