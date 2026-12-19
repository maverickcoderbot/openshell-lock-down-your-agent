# Part 2: Your first sandbox

```bash
time openshell sandbox create --no-keep --no-auto-providers -- sh -c 'echo hello from inside the sandbox; whoami'

openshell sandbox create --name demo --no-auto-providers   # look around, then: exit 0
openshell sandbox list
openshell sandbox get demo
openshell sandbox delete demo

# our own image: the default image + curl
cd agent-tools && docker build -t agent-tools:1.0 . && cd ..
openshell sandbox create --name tools --from agent-tools:1.0 --no-auto-providers

# background sandbox
openshell sandbox create --name worker --detach --no-auto-providers -- sleep 600
openshell sandbox exec worker -- whoami
docker ps --format 'table {{.Image}}\t{{.Status}}\t{{.Names}}'   # two containers: workload + supervisor
openshell sandbox delete worker

# files on purpose
cd upload-demo
openshell sandbox create --name files --from agent-tools:1.0 --detach --no-auto-providers -- sleep 3600
openshell sandbox upload files notes.txt
openshell sandbox exec files -- cat /sandbox/notes.txt
openshell sandbox stop files && openshell sandbox start files
openshell sandbox delete files
```
