def handle_create_task(body: dict) -> tuple[int, dict]:
    if not isinstance(body.get("title"), str) or body.get("cents", -1) < 0:
        return 422, {"error": {"code": "INVALID_INPUT", "message": "Bad task"}}
    return 201, {"id": "5b1e9c4a7d20", "title": body["title"], "cents": body["cents"]}

cases = [({"title": "Sync", "cents": 1200}, 201), ({"title": "Bad", "cents": -5}, 422)]
for payload, expected_status in cases:
    status, resp = handle_create_task(payload)
    assert status == expected_status
    if status == 201:
        assert set(resp.keys()) == {"id", "title", "cents"}
    else:
        assert set(resp["error"].keys()) == {"code", "message"}
    print(status, resp)
