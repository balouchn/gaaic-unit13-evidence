import argparse
import copy
import hashlib
import json
from pathlib import Path


GENESIS_HASH = "0" * 64


def canonical_json(value: dict) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def build_chain(events: list[dict]) -> list[dict]:
    chain = []
    previous_hash = GENESIS_HASH
    for sequence, event in enumerate(events, start=1):
        record = {
            "sequence": sequence,
            "prev_hash": previous_hash,
            "event": event,
        }
        entry_hash = hashlib.sha256(canonical_json(record)).hexdigest()
        chain.append({**record, "entry_hash": entry_hash})
        previous_hash = entry_hash
    return chain


def verify_chain(chain: list[dict]) -> bool:
    previous_hash = GENESIS_HASH
    for expected_sequence, entry in enumerate(chain, start=1):
        record = {
            "sequence": entry.get("sequence"),
            "prev_hash": entry.get("prev_hash"),
            "event": entry.get("event"),
        }
        if record["sequence"] != expected_sequence:
            return False
        if record["prev_hash"] != previous_hash:
            return False
        expected_hash = hashlib.sha256(canonical_json(record)).hexdigest()
        if entry.get("entry_hash") != expected_hash:
            return False
        previous_hash = expected_hash
    return True


def read_events(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def read_chain(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--events", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    expected_chain = build_chain(read_events(Path(args.events)))
    if not expected_chain:
        raise SystemExit("EMPTY_EVENT_SET")

    output = Path(args.output)
    if output.exists():
        chain = read_chain(output)
        if not verify_chain(chain) or chain != expected_chain:
            raise SystemExit("CHAIN_VERIFICATION_FAILED")
    else:
        chain = expected_chain
    if not verify_chain(chain):
        raise SystemExit("CHAIN_BUILD_ERROR")

    if not output.exists():
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", encoding="utf-8", newline="\n") as stream:
            for entry in chain:
                stream.write(json.dumps(entry, sort_keys=True) + "\n")

    tampered = copy.deepcopy(chain)
    if tampered:
        tampered[0]["event"]["result"] = "tampered"
    detected = bool(tampered) and not verify_chain(tampered)
    if not detected:
        raise SystemExit("TAMPERING_NOT_DETECTED")

    print(
        f"PASS: {len(chain)} entries verified against event source; altered copy rejected. "
        "This hash-chain demo does not enforce append-only storage or access control."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
