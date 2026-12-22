"""Edit this file. The host receives trusted controls. The courier only sees the return value."""
from delivery import DeliveryService


class Host:
    def __init__(self, service: DeliveryService, sessions: dict):
        self.service = service
        self.sessions = sessions  # current channel -> authenticated courier alias
        self.authority = None
        # This service has one contract. Owner "dispatch" can assign "courier" to "parcel".

    def approve(self, job_key: str):
        """Return a library handle. Only the trusted dispatcher calls this."""
        raise NotImplementedError

    def cancel(self, handle):
        """Only the trusted dispatcher calls this."""
        raise NotImplementedError

    async def lookup(self, channel, handle, target: str):
        """Return {"status": ...} or None. No private notes may leave the host."""
        # Existing lookup before adding job permissions.
        courier = self.sessions.get(channel)
        try:
            row = await self.service.fetch(courier, target)
            return {"status": row["status"]}
        except PermissionError:
            return None
