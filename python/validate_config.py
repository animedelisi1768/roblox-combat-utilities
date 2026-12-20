import json
import sys
from pathlib import Path


def validate_balance_file(path: Path) -> list[str]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))

    if not isinstance(data, dict) or "weapons" not in data:
        return ["Missing top-level 'weapons' object."]

    for name, stats in data["weapons"].items():
        if stats.get("damage", 0) <= 0:
            errors.append(f"{name}: damage must be positive")
        if stats.get("cooldown", 0) < 0:
            errors.append(f"{name}: cooldown cannot be negative")

    return errors


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("config.sample.json")
    issues = validate_balance_file(target)
    if issues:
        for item in issues:
            print(f"ERROR: {item}")
        sys.exit(1)
    print("OK: Configuration is valid.")
