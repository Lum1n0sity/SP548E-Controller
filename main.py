import asyncio
from bleak import BleakClient

DEVICE_ADDRESS = "58:22:24:01:37:75"  # your device MAC
CHARACTERISTIC_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"  # write here

# Switch to RGB/single-color mode
data_mode = bytes.fromhex("A06301BE")

# Set solid color to RED (R=255, G=0, B=0)
# 55 R G B
data_color = bytes.fromhex("7e000503ff000000ef")

async def main():
    print(f"Connecting to {DEVICE_ADDRESS}...")
    async with BleakClient(DEVICE_ADDRESS) as client:
        print("Connected")

        # Set to single color mode
        await client.write_gatt_char(CHARACTERISTIC_UUID, data_mode, response=False)
        print("Mode set to RGB")

        # Set to red
        await client.write_gatt_char(CHARACTERISTIC_UUID, data_color, response=False)
        print("Color set to red")

if __name__ == "__main__":
    asyncio.run(main())
