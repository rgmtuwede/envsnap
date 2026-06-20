import json
from datetime import datetime
from pathlib import Path

SNAP_DIR = Path.home() / ".envsnap"

class SnapshotStore:
    def __init__(self):
        SNAP_DIR.mkdir(parents=True, exist_ok=True)

    def save(self, name, env, encrypted=False):
        data = {
            "name": name,
            "created": datetime.now().isoformat(),
            "encrypted": encrypted,
            "variables": env,
        }
        path = SNAP_DIR / f"{name}.json"
        path.write_text(json.dumps(data, indent=2))

    def load(self, name):
        path = SNAP_DIR / f"{name}.json"
        if not path.exists():
            raise FileNotFoundError(f"Snapshot '{name}' not found")
        data = json.loads(path.read_text())
        return data["variables"]

    def list_all(self):
        snaps = []
        for f in sorted(SNAP_DIR.glob("*.json")):
            data = json.loads(f.read_text())
            snaps.append({
                "name": data["name"],
                "created": data["created"],
                "count": len(data["variables"]),
                "encrypted": data.get("encrypted", False),
            })
        return snaps

    def export(self, name, env, fmt, output=None):
        if not output:
            ext = {"dotenv": ".env", "json": ".json", "yaml": ".yaml"}
            output = f"{name}{ext[fmt]}"

        if fmt == "dotenv":
            lines = [f"{k}={v}" for k, v in sorted(env.items())]
            Path(output).write_text("\n".join(lines) + "\n")
        elif fmt == "json":
            Path(output).write_text(json.dumps(env, indent=2))
        elif fmt == "yaml":
            import yaml
            Path(output).write_text(yaml.dump(env, default_flow_style=False))
        return output
