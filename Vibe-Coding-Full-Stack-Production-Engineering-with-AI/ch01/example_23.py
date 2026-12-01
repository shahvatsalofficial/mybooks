sample = {"paths": {"/v1/orders": {"post": {"responses": {"400": {"content": {"application/json": {}}}}}}}}
print(audit_error_envelopes(sample))
