sample_code = """
import os
DB_URL = os.getenv("DB_URL")
STRIPE_API_KEY = "sk_live_" + "EXAMPLE_TEST_KEY_0001"
"""
print(scan_python_secrets(sample_code))
