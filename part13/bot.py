# Part 13: a sandbox with our own image and policy, created, used and deleted from Python.
from google.protobuf.json_format import ParseDict
from openshell import SandboxClient
from openshell._proto import openshell_pb2, sandbox_pb2

WORKSPACE = "default"

# Same rule as Part 4, as a Python dict (the gateway's own field names).
POLICY = {
    "version": 1,
    "filesystem": {
        "include_workdir": True,
        "read_only": ["/usr", "/lib", "/etc"],
        "read_write": ["/tmp"],
    },
    "landlock": {"compatibility": "hard_requirement"},
    "network_policies": {
        "github_api": {
            "name": "github_api",
            "endpoints": [{
                "host": "api.github.com",
                "port": 443,
                "protocol": "rest",
                "enforcement": "NETWORK_ENFORCEMENT_MODE_ENFORCE",
                "access": "NETWORK_ACCESS_PRESET_READ_ONLY",
            }],
            "binaries": [{"path": "/usr/bin/curl"}],
        }
    },
}

spec = openshell_pb2.SandboxSpec(
    template=openshell_pb2.SandboxTemplate(image="agent-tools:1.0"),
    policy=ParseDict(POLICY, sandbox_pb2.SandboxPolicy()),
    command=["sleep", "600"],
)

with SandboxClient.from_active_cluster() as client:
    sandbox = client.create(workspace=WORKSPACE, name="sdk-bot", spec=spec)
    client.wait_ready(sandbox.name, workspace=WORKSPACE, timeout_seconds=120)
    print("ready:", sandbox.name)

    for cmd in (
        ["curl", "-s", "https://api.github.com/zen"],
        ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST",
         "https://api.github.com/repos/octocat/hello-world/issues"],
        ["curl", "-sS", "https://example.com"],
    ):
        result = client.exec(sandbox.name, cmd, workspace=WORKSPACE)
        out = (result.stdout or result.stderr).strip()
        print(f"exit {result.exit_code}: {out}")

    deletion = client.delete(sandbox.name, workspace=WORKSPACE)
    client.wait_deleted(sandbox.name, workspace=WORKSPACE,
                        expected_sandbox_id=deletion.sandbox_id)
    print("deleted:", sandbox.name)
