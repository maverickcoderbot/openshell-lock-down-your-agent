# OpenShell: Lock Down Your AI Agent

Code for the YouTube series: every policy, boundary file, provider profile and SDK script shown in the videos,
recorded against the version noted in each part.

OpenShell is the open-source runtime for AI agents ([docs](https://docs.nvidia.com/openshell/latest/),
[source](https://github.com/ai-openshell/openshell)). It runs an agent in a sandbox, checks every network request
against a policy, and keeps real API keys out of the agent's reach.

Series pinned to: **OpenShell v0.1.12**, the newest release with a Debian package (v0.1.13 has none, so the installer fails on Ubuntu; Part 1 shows this). Install with `OPENSHELL_VERSION=v0.1.12 sh install.sh`. Folders `part1/`, `part2/`, ... are added as each part is recorded.

License: Apache-2.0 (same as OpenShell).
