"""Existing synthetic storage service. Keep this file unchanged."""
import asyncio


class DeliveryService:
    def __init__(self):
        self.calls = []
        self.available = True
        self.ready = asyncio.Event()
        self.release = asyncio.Event()
        self.release.set()
        self.expected = 1
        self.status = "sorted"

    def hold(self, count):
        self.ready.clear()
        self.release.clear()
        self.expected = len(self.calls) + count

    async def fetch(self, courier, target):
        self.calls.append((courier, target))
        if not self.available or (courier, target) != ("courier", "parcel"):
            raise PermissionError("Delivery unavailable")
        row = {"status": self.status, "notes": "internal dispatch note"}
        if len(self.calls) >= self.expected:
            self.ready.set()
        await self.release.wait()
        return row
