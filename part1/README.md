# Part 1: What OpenShell is + install

Recorded on Ubuntu 24.04 in WSL2 with Docker Engine 29.10.2 (from Docker's apt repo, not the snap).

```bash
# read the installer before running it
curl -fsSL https://raw.githubusercontent.com/ai-openshell/openshell/main/install.sh -o install.sh
sh install.sh --help

# the newest release (v0.1.13) has no .deb, so on Ubuntu this fails:
OPENSHELL_VERSION=v0.1.13 sh install.sh

# the newest release with a .deb (this series uses it):
OPENSHELL_VERSION=v0.1.12 sh install.sh

openshell --version        # openshell 0.1.12
openshell status           # Status: Connected
openshell gateway list
systemctl --user is-active openshell-gateway
```
