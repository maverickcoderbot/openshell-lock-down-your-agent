# Part 16: lock down our own agent
Uses the FAKE key provider from Part 6 (`demo-key`) and a local Ollama (qwen3:14b) on the host at port 11500.
```bash
docker build -t lockdown-agent:1.0 .
openshell sandbox create --name agent --from lockdown-agent:1.0 --policy capstone-policy.yaml \
  --provider demo-key --env OLLAMA_URL=http://host.openshell.internal:11500 --detach -- sleep 3600
cd project && openshell sandbox upload agent notes.md && cd ..
openshell sandbox exec agent -- /app/.venv/bin/python /app/agent.py
openshell sandbox get agent --policy-only > live.yaml && openshell-prover check live.yaml --boundary boundary.yaml
```
`project/notes.md` contains a prompt injection on purpose.
