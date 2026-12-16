import json
with open("data.json", 'r') as f:
    data = json.load(f)


for branchname, id, info in data.list():
    print(branchname)
    print(id)
    print(info)