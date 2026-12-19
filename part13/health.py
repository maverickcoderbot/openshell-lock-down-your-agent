# The docs' first example: connect to the gateway the CLI already uses.
from openshell import SandboxClient

with SandboxClient.from_active_cluster() as client:
    health = client.health()
    print(health.version)
