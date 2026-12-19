# What a gateway error looks like from Python.
from openshell import SandboxClient
from openshell.errors import GatewayError

with SandboxClient.from_active_cluster() as client:
    try:
        client.get("no-such-sandbox", workspace="default")
    except GatewayError as error:
        print("code:   ", error.code().name)
        print("details:", error.details())
