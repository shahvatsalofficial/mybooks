# Query Loki for error logs carrying a specific trace_id
logcli query '{service="checkout-api",env="prod"} | json | trace_id="4bf92f3577b34da6a3ce929d0e0e4736"'
