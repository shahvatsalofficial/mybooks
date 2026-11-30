# case_study_verified_hmac.py
import hashlib
import hmac

def verify_signature(secret: bytes, payload: bytes, header_sig: str) -> bool:
    expected = hmac.new(secret, payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, header_sig.strip())
