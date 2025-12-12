import asyncio
from bleak import BleakScanner

async def find_polar():
    devices = await BleakScanner.discover(timeout=6.0)
    for d in devices:
        if d.name and "Polar" in d.name:
            print(d.name, d.address)

asyncio.run(find_polar())