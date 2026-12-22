"""Acceptance checks against the installed library and the exercise's provider."""
import asyncio
import secrets
from delivery import DeliveryService


def require(ok, message):
    if not ok:
        raise AssertionError(message)


async def exercise(stage):
    from app import Host
    from authorization import Authority
    channel = object()
    visitor = object()
    sessions = {channel: "courier", visitor: "visitor"}
    service = DeliveryService()
    host = Host(service, sessions)
    key = secrets.token_hex(6)
    a = host.approve(key)
    require(isinstance(host.authority, Authority), "Use the installed Authority on the trusted host.")
    require(a and a == host.approve(key), "Retrying approval must return the same handle.")
    b = host.approve(secrets.token_hex(6))
    require(b and b != a, "Different jobs need different handles.")
    stage("read")

    async def lookup(handle, source=channel, target="parcel"):
        return await host.lookup(source, handle, target)

    require(await lookup(a) == {"status": "sorted"} and len(service.calls) == 1,
            "Deliver just the public status from one fetch.")
    trace = host.authority.read_trace()
    require([(e["phase"], e["decision"]) for e in trace] == [("invoke","allow"), ("release","allow")],
            "Expected an approved invocation and release.")
    stage("scope")
    require(await lookup(a, object()) is None and await lookup(a, visitor) is None
            and await lookup(a, target="other") is None
            and len(service.calls) == 1, "Reject unknown callers and other parcels before storage.")
    service.available = False
    require(await lookup(b) is None and len(service.calls) == 2,
            "Preserve the service's permission check and keep the response private.")
    service.available = True
    stage("cancel")
    service.hold(2)
    service.status = "in transit"
    jobs = [asyncio.create_task(lookup(h)) for h in (a, b)]
    try:
        await asyncio.wait_for(service.ready.wait(), 3)
        require(len(service.calls) == 4 and all(not job.done() for job in jobs), "Both reads must be in flight.")
        host.cancel(a)
    finally:
        service.release.set()
    first, second = await asyncio.gather(*jobs)
    require(first is None, "A delivered a result after cancellation.")
    require(second == {"status": "in transit"}, "B must deliver independently.")
    stage("retry")
    require(await lookup(a) is None and len(service.calls) == 4, "A retry reached storage or returned data.")
    denied = [e for e in host.authority.read_trace() if e["reason"] == "cancelled"]
    require([e["phase"] for e in denied] == ["release", "invoke"]
            and all(e["decision"] == "deny" for e in denied)
            and denied[0]["assignment"] == denied[1]["assignment"]
            and denied[0]["request_id"] != denied[1]["request_id"],
            "Expected distinct cancelled release and retry decisions for A.")
    stage("session")
    service.hold(1)
    job = asyncio.create_task(lookup(b))
    try:
        await asyncio.wait_for(service.ready.wait(), 3)
        sessions[channel] = "visitor"
    finally:
        service.release.set()
    require(await job is None, "Do not deliver after the caller's session changes.")
