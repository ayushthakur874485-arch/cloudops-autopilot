
from fastapi import APIRouter, HTTPException

from app.services.aws.sts import (
    get_aws_identity,
    assume_customer_role
)

router = APIRouter(prefix="/aws", tags=["AWS Integration"])


@router.get("/identity")
def aws_identity():
    try:
        return get_aws_identity()

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="AWS identity verification failed."
        )


@router.get("/customer-connection")
def customer_connection():
    try:
        return assume_customer_role()

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="Customer AWS connection failed."
        )
