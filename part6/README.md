# Part 6 (FAKE key only)
```bash
openshell profile import -f echo-demo.yaml
export DEMO_API_KEY=sk-demo-NOT-A-REAL-KEY-4242
openshell provider create --name demo-key --type echo-demo --credential DEMO_API_KEY
openshell sandbox create --name keys --from agent-tools:1.0 --provider demo-key --detach -- sleep 3600
```
