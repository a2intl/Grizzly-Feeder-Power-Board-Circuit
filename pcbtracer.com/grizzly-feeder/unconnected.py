import json
import sys

with open(sys.argv[1], "r") as f:
    data = json.load(f)

# Adjust keys if your export version nests objects under a specific board/project key
objects = data.get("objects", data) if isinstance(data, dict) else data

# Gather all node IDs referenced by traces, nets, or component pins
connected_ids = set()

for net in data.get("nets", []):
    connected_ids.update(net.get("nodes", []))
    connected_ids.update(net.get("nodeIds", []))

for trace in data.get("traces", []):
    connected_ids.update(trace.get("nodes", []))
    for key in ("startNodeId", "endNodeId", "from", "to"):
        if key in trace:
            connected_ids.add(trace[key])

for comp in data.get("components", []):
    for pin in comp.get("pins", []):
        for key in ("nodeId", "padId", "viaId", "connectedTo"):
            if pin.get(key):
                connected_ids.add(pin[key])

# Check pads and vias against connected IDs
for category in ("pads", "vias"):
    items = data.get(category, [])
    orphans = [
        item for item in items
        if item.get("id") not in connected_ids and item.get("nodeId") not in connected_ids
    ]
    print(f"Unconnected {category}: {len(orphans)}")
    for o in orphans:
        print(f"  ID: {o.get('id') or o.get('nodeId')} | Pos: ({o.get('x')}, {o.get('y')}) | Layer: {o.get('layer', 'both')}")

