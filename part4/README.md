# Part 4: Your first network policy
```bash
openshell policy update demo --rule-name github_api --binary /usr/bin/curl \
  --add-endpoint api.github.com:443:read-only:rest:enforce --wait
openshell sandbox exec demo -- curl -s https://api.github.com/zen       # works
openshell sandbox exec demo -- curl -s -X POST https://api.github.com/repos/octocat/hello-world/issues  # policy_denied
openshell sandbox exec demo -- bash -c "cp /usr/bin/curl /tmp/mycurl && /tmp/mycurl -sS https://api.github.com/zen"  # denied: wrong binary
openshell policy get demo --full
openshell sandbox delete demo
```
