from uuid import uuid4
import boto3
from fastapi import APIRouter, Depends
from pydantic import BaseModel

router = APIRouter(prefix="/v1/exports", tags=["exports"])
s3_client = boto3.client("s3", region_name="us-east-1")


class PresignResponse(BaseModel):
    export_id: str
    upload_url: str
    expires_in: int


@router.post("/presign", response_model=PresignResponse)
async def create_presigned_upload(tenant_id: str) -> PresignResponse:
    export_id = str(uuid4())
    object_key = f"exports/{tenant_id}/{export_id}.csv"
    url = s3_client.generate_presigned_url(
        ClientMethod="put_object",
        Params={
            "Bucket": "pulseledger-exports-prod",
            "Key": object_key,
            "ContentType": "text/csv",
        },
        ExpiresIn=120,
    )
    return PresignResponse(export_id=export_id, upload_url=url, expires_in=120)
