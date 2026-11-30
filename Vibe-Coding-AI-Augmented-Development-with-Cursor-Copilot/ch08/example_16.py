# case_study_pr_triage.py
from recipe_8_1_release_gate import run_release_gate
from recipe_8_2_tls_verify_guard import find_tls_bypasses

PR_SRC = "import fastapi_hmac_verify\nimport httpx\nhttpx.post('https://cb.local', verify=False)\n"
LOCK = "httpx==0.27.2\nfastapi==0.115.0\n"
DIFF = "diff --git a/a.py b/a.py\n" + ("+x = 1\n" * 480)
errors = run_release_gate(PR_SRC, LOCK, DIFF, {"app"})
tls_hits = find_tls_bypasses(PR_SRC)
print(errors)
print("TLS_BYPASS_LINES:", tls_hits)
