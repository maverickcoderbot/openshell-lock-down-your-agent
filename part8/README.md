# Part 8: policy advisor
Inside the sandbox (advisor enabled): `curl -s -X POST http://policy.local/v1/proposals -H "Content-Type: application/json" --data @zen-proposal.json`
On the host: `openshell rule get advisor --status pending`, `openshell rule approve|reject ...`
