import json
import sys
import uuid
from datetime import datetime, timezone
from typing import Iterable, Mapping


REQUIRED_FIELDS = (
    "ts",
    "corr_id",
    "actor",
    "action",
    "src_ip",
    "target",
    "result",
    "auth_kid",
)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def new_corr_id() -> str:
    return uuid.uuid4().hex


def corr_id_from_headers(headers: Mapping[str, str]) -> str:
    for name, value in headers.items():
        if name.lower() == "x-corr-id" and value.strip():
            return value.strip()
    return new_corr_id()


def audit_event(actor: str, action: str, src_ip: str, target: str,
                result: str, auth_kid: str, corr_id: str) -> dict:
    event = {
        "ts": utc_now(),
        "corr_id": corr_id,
        "actor": actor,
        "action": action,
        "src_ip": src_ip,
        "target": target,
        "result": result,
        "auth_kid": auth_kid,
    }
    missing = [field for field in REQUIRED_FIELDS if field not in event]
    if missing:
        raise ValueError("Missing audit fields: " + ", ".join(missing))
    return event


def emit(event: Mapping[str, object], sink=sys.stdout) -> None:
    sink.write(json.dumps(event, sort_keys=True) + "\n")
    sink.flush()


def propagate_corr_id(headers: Mapping[str, str], corr_id: str) -> dict:
    outbound = {
        name: value
        for name, value in headers.items()
        if name.lower() != "x-corr-id"
    }
    outbound["x-corr-id"] = corr_id
    return outbound


def replay_five_hops(corr_id: str = "8f2c1a") -> Iterable[dict]:
    hops = (
        ("gateway", "checkout.accepted", "10.2.7.9", "session/ab12", "allow", "kid-3"),
        ("svc-auth", "auth.token_verified", "10.2.7.10", "actor/svc-telemetry", "allow", "kid-3"),
        ("svc-orders", "orders.delete", "10.2.7.11", "order/5591", "allow", "kid-3"),
        ("svc-payments", "payment.capture_checked", "10.2.7.12", "order/5591", "allow", "kid-3"),
        ("svc-database", "database.orders.delete", "10.2.7.13", "order/5591", "allow", "kid-3"),
    )
    for actor, action, src_ip, target, result, auth_kid in hops:
        yield audit_event(actor, action, src_ip, target, result, auth_kid, corr_id)


if __name__ == "__main__":
    for audit in replay_five_hops():
        emit(audit)
