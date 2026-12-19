# Part 15: OpenShell on Kubernetes (kind + Calico) — LOCAL EVALUATION ONLY
```bash
kind create cluster --name openshell --config kind-calico.yaml
kubectl apply -f https://raw.githubusercontent.com/projectcalico/calico/v3.33.1/manifests/calico.yaml
# prove the network plugin enforces NetworkPolicy BEFORE installing OpenShell (deny-egress.yaml)
kubectl apply -f https://github.com/kubernetes-sigs/agent-sandbox/releases/download/v1.0.15/sandbox.yaml
kubectl create namespace openshell
helm upgrade --install openshell oci://quay.io/ai-openshell/charts/openshell --version 0.1.12 -n openshell -f values-local.yaml
kubectl -n openshell port-forward svc/openshell 18080:8080
# copy the openshell-client-tls bundle AFTER the gateway pod is Ready (see docs), then:
openshell gateway add https://127.0.0.1:18080 --local --name k8s
```
values-local.yaml uses `allow_unauthenticated_users` (docs: unsafe dev escape hatch). Never on a shared cluster.
Cedar: chart `--version 0.0.0-dev` in another namespace runs `github-read.cedar`.
