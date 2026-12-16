from datetime import datetime, timezone
from uuid import UUID
import pytest
from fastapi import HTTPException
from hypothesis import given, strategies as st
from app.routes.ledger import decode_cursor, encode_cursor


@given(
    dt=st.datetimes(
        min_value=datetime(2020, 1, 1),
        max_value=datetime(2035, 12, 31),
        timezones=st.just(timezone.utc),
    ),
    uid=st.uuids(),
)
def test_cursor_round_trip_invariance(dt: datetime, uid: UUID) -> None:
    encoded = encode_cursor(dt, uid)
    decoded_dt, decoded_uid = decode_cursor(encoded)
    assert decoded_dt == dt
    assert decoded_uid == uid


@given(garbage=st.text(min_size=1, max_size=128))
def test_malformed_cursor_never_crashes_500(garbage: str) -> None:
    try:
        decode_cursor(garbage)
    except HTTPException as exc:
        assert exc.status_code == 400
