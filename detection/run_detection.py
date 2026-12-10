import argparse
import json
import re
from pathlib import Path


def rule_is_supported(rule_text: str) -> bool:
    action = re.search(
        r'^\s*action:\s*["\']?orders\.delete["\']?\s*$',
        rule_text,
        re.MULTILINE,
    )
    actor = re.search(
        r'^\s*actor\|startswith:\s*["\']?svc-["\']?\s*$',
        rule_text,
        re.MULTILINE,
    )
    return action is not None and actor is not None


def matches(event: dict) -> bool:
    return (
        event.get("action") == "orders.delete"
        and isinstance(event.get("actor"), str)
        and event["actor"].startswith("svc-")
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rule", required=True)
    parser.add_argument("--events", required=True)
    parser.add_argument("--expect-fires", type=int, required=True)
    args = parser.parse_args()

    rule_text = Path(args.rule).read_text(encoding="utf-8")
    if not rule_is_supported(rule_text):
        raise SystemExit("RULE_LOAD_ERROR")

    fires = []
    label_counts = {"true_positive": 0, "benign_look_alike": 0}
    with Path(args.events).open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            event = json.loads(line)
            label = event.get("label")
            if label not in label_counts:
                raise SystemExit(f"EVENT_LABEL_ERROR: line {line_number}")
            label_counts[label] += 1
            matched = matches(event)
            if label == "true_positive" and not matched:
                raise SystemExit(f"TRUE_POSITIVE_MISSED: line {line_number}")
            if label == "benign_look_alike" and matched:
                raise SystemExit(f"BENIGN_EVENT_MATCHED: line {line_number}")
            if matched:
                fires.append(event)

    if label_counts != {"true_positive": 1, "benign_look_alike": 1}:
        raise SystemExit(f"EVENT_SET_ERROR: expected one event per label, got {label_counts}")
    if len(fires) != args.expect_fires:
        raise SystemExit(f"DETECTION_REGRESSED: expected {args.expect_fires}, got {len(fires)}")

    print(
        f"PASS: {label_counts['true_positive']} true positive detected; "
        f"{label_counts['benign_look_alike']} benign look-alike ignored; "
        f"{len(fires)} total match(es)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
