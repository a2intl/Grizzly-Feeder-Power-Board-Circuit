import json
import shutil
import sys
from pathlib import Path

def convert_pads_to_vias(input_path: str):
    src = Path(input_path)
    if not src.exists():
        print(f"Error: File '{src}' not found.")
        sys.exit(1)

    # 1. Create a safety backup before modifying anything
    backup_path = src.with_suffix(src.suffix + ".bak")
    shutil.copy2(src, backup_path)
    print(f"Backup created: {backup_path}")

    with open(src, "r", encoding="utf-8") as f:
        data = json.load(f)

    converted_count = 0

    def transform_pad_dict(item: dict) -> dict:
        """Converts a single pad dictionary into a via dictionary."""
        via = dict(item)
        # Update type/kind identifiers if present
        for key in ("type", "kind", "shapeType", "objectType"):
            if key in via and str(via[key]).lower() == "pad":
                via[key] = "via"

        # Vias pass through all layers, so remove single-layer bindings
        for layer_key in ("layer", "side", "boardSide"):
            if layer_key in via:
                via.pop(layer_key)

        return via

    # Case A: Top-level separate arrays (e.g., data["pads"] and data["vias"])
    if isinstance(data, dict) and "pads" in data and isinstance(data["pads"], list):
        vias_list = data.setdefault("vias", [])
        for pad in data["pads"]:
            vias_list.append(transform_pad_dict(pad))
            converted_count += 1
        data["pads"] = []

    # Case B: Unified object/element list (e.g., data["objects"] or data["elements"])
    def walk_and_convert(node):
        nonlocal converted_count
        if isinstance(node, dict):
            # Check if this dict itself represents a pad
            is_pad = any(
                k in node and str(node[k]).lower() == "pad"
                for k in ("type", "kind", "shapeType", "objectType")
            )
            if is_pad:
                converted_count += 1
                return transform_pad_dict(node)

            # Otherwise recurse into values
            for k, v in list(node.items()):
                node[k] = walk_and_convert(v)
            return node

        elif isinstance(node, list):
            return [walk_and_convert(elem) for elem in node]

        return node

    data = walk_and_convert(data)

    # Save modified JSON
    output_path = src.with_name(f"{src.stem}_vias{src.suffix}")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"Done! Converted {converted_count} pad(s) to vias.")
    print(f"Saved updated project to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 pads_to_vias.py <your_project.json>")
        sys.exit(1)
    convert_pads_to_vias(sys.argv[1])
