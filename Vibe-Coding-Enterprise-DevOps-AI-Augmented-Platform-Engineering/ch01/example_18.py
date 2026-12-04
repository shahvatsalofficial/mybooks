compliant_plan = json.dumps({
    "resource_changes": [{
        "address": "module.data.aws_db_instance.ledger",
        "type": "aws_db_instance",
        "change": {"actions": ["create"], "after": {"storage_encrypted": True, "deletion_protection": True}},
    }]
})
ok, errs = verify_data_layer(compliant_plan)
assert ok and errs == []
print("CASE_STUDY_GATE: PASS")
