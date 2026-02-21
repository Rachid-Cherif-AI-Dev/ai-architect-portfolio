import sys
from diff_engine import compute_diff
from risk_engine import assess_risk
from storage_local import save_json


def read_text_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main() -> None:
    print("STARTING MAIN")

    # Usage: python .\main.py old.txt new.txt
    if len(sys.argv) != 3:
        print("Usage: python .\\main.py old.txt new.txt")
        sys.exit(1)

    old_path = sys.argv[1]
    new_path = sys.argv[2]

    old_version = read_text_file(old_path)
    new_version = read_text_file(new_path)

    changes = compute_diff(old_version, new_version)
    if not changes:
        print("No regulatory drift detected.")
        save_json([], "output/report.json")
        return

    final_changes = []
    for change in changes:
        final_changes.append(assess_risk(change))

    print(final_changes)
    save_json(final_changes, "output/report.json")
    print("✅ Report saved to output/report.json")


if __name__ == "__main__":
    main()