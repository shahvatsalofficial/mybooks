import hashlib
import hmac
from fastapi import Depends, Header, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_session
from app.models import ApiKeyModel


def require_scope(required_scope: str):
    async def _verify(
        authorization: str = Header(...),
        session: AsyncSession = Depends(get_session),
    ) -> ApiKeyModel:
        if not authorization.startswith("Bearer pl_"):
            raise HTTPException(status_code=401, detail="Invalid API key format")
        raw_key = authorization.removeprefix("Bearer ").strip()
        prefix = raw_key[:16]
        record = (
            await session.execute(select(ApiKeyModel).where(ApiKeyModel.key_prefix == prefix))
        ).scalar_one_or_none()

        expected_hash = hashlib.sha256(raw_key.encode("utf-8")).hexdigest()
        if not record or not record.is_active or not hmac.compare_digest(record.key_hash, expected_hash):
            raise HTTPException(status_code=401, detail="Unauthorized API key")

        if required_scope not in record.scopes:
            raise HTTPException(status_code=403, detail=f"Missing required scope: {required_scope}")
        return record

    return _verify
