"""Validate every JSON file in both packs (used by CI and locally)."""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
count = 0
for pack in ("EdgeCrafters_BP", "EdgeCrafters_RP"):
    for root, _, files in os.walk(os.path.join(ROOT, pack)):
        for f in files:
            if f.endswith(".json"):
                p = os.path.join(root, f)
                count += 1
                try:
                    json.load(open(p))
                except Exception as e:
                    bad += 1
                    print("INVALID:", p, e)
print(f"{count} JSON files checked, {bad} invalid")
sys.exit(1 if bad else 0)
