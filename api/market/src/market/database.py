import json

shipments = {}

with open("src/shipments.json", "r") as f:
    data = json.load(f)

    for value in data:
        shipments[value["id"]] = value


def save():
    with open("src/shipments.json", "w") as f:
        json.dump(list(shipments.values()), f, indent=2)
        

