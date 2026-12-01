old_s = {"Order": {"properties": {"id": {}, "total": {}}, "required": ["id"]}}
new_s = {"Order": {"properties": {"id": {}}, "required": ["id", "currency"]}}
for msg in diff_component_fields(old_s, new_s):
    print(msg)
