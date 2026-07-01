# Projection module
import json

def project(candidate, config_path="config/default.json"):
    with open(config_path, "r") as f:
        config = json.load(f)

    fields = config.get("fields", [])

    if not fields:
        return candidate

    output = {}
    for field in fields:
        if field in candidate:
            output[field] = candidate[field]

    return output