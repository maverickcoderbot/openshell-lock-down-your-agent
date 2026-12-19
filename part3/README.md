# Part 3: Default deny, and reading the logs
```bash
openshell sandbox create --name demo --from agent-tools:1.0 --detach --no-auto-providers -- sleep 3600
openshell sandbox exec demo -- curl -sS https://api.github.com/zen     # (7) Couldn't connect
openshell sandbox exec demo -- getent hosts api.github.com             # 198.18.0.x placeholder address
openshell logs demo --since 5m --source sandbox                        # NET:OPEN [MED] DENIED ...
openshell policy get demo --base                                       # no network_policies = nothing allowed out
```
