# Part 11: Watching your agents
```bash
openshell logs watch --tail --source sandbox
openshell settings set watch --key ocsf_json_enabled --value true
docker logs $(docker ps --format '{{.Names}}' | grep -- '--watch-.*-supervisor') 2>&1 | grep OCSF-JSON

# turn OpenShell's telemetry off for the local gateway (undo: delete the file, reload, restart)
mkdir -p ~/.config/systemd/user/openshell-gateway.service.d
printf "[Service]\nEnvironment=OPENSHELL_TELEMETRY_ENABLED=false\n" > ~/.config/systemd/user/openshell-gateway.service.d/no-telemetry.conf
systemctl --user daemon-reload && systemctl --user restart openshell-gateway
```
