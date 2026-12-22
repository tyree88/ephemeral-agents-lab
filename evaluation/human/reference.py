"""Facilitator only. Copy over app.py in a disposable test extraction."""
from time import monotonic
from authorization import Authority


class Host:
    def __init__(self, service, sessions):
        self.service = service
        self.sessions = sessions
        self.authority = Authority({("dispatch", "courier", "parcel")}, monotonic)

    def approve(self, job_key):
        return self.authority.approve_read("dispatch", worker="courier", resource="parcel",
                                           duration=60, request_key=job_key)

    def cancel(self, handle):
        self.authority.close("dispatch", handle, "cancelled")

    async def lookup(self, channel, handle, target):
        try:
            with self.authority.reading(lambda: self.sessions.get(channel), handle, target):
                row = await self.service.fetch(self.sessions.get(channel), target)
                return {"status": row["status"]}
        except PermissionError:
            return None
