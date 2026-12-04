bad_pod = {"hostNetwork": True, "volumes": [{"name": "sock", "hostPath": {"path": "/var/run"}}]}
assert len(check_host_isolation("rogue-pod", bad_pod)) == 2
