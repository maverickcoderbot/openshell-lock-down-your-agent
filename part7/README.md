# Part 7: Run your first agent (OpenCode + OpenRouter free model)
```bash
openshell profile import --url https://raw.githubusercontent.com/ai-openshell/openshell/main/providers/openrouter.yaml
read -r -s OPENROUTER_API_KEY && export OPENROUTER_API_KEY   # paste your key; nothing shows
openshell provider create --name openrouter --type openrouter --from-existing && unset OPENROUTER_API_KEY
openshell sandbox create --name my-agent --from ghcr.io/anomalyco/opencode:latest --provider openrouter --detach -- sleep 3600
openshell sandbox exec my-agent -- sh -c "opencode run -m openrouter/nvidia/nemotron-3.5-lightning:free 'Fetch https://api.github.com/zen and tell me exactly what it says.' </dev/null"
openshell logs my-agent --since 15m --source sandbox
openshell rule get my-agent --status pending
```
