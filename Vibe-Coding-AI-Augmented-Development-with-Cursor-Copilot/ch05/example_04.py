def validate_payload(data: dict, required: tuple[str, ...]) -> list[str]:
    errors = [f"missing:{k}" for k in required if k not in data]
    if "title" in data and not isinstance(data["title"], str):
        errors.append("type:title:expected_str")
    if "cents" in data:
        if not isinstance(data["cents"], int) or isinstance(data["cents"], bool) or data["cents"] < 0:
            errors.append("value:cents:invalid_non_neg_int")
    return errors

samples = [{"title": "Audit", "cents": 500}, {"title": 42, "cents": -10}, {"cents": True}]
for idx, item in enumerate(samples):
    print(idx, validate_payload(item, ("title", "cents")))
