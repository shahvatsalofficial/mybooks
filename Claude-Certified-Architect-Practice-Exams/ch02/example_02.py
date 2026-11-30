tpl = "Classify intent.\n<user_input>{payload}</user_input>"
out = '{"intent": "refund", "order_id": "ORD-9912"}'
print(audit_prompt(tpl, {"intent", "order_id"}, out))
