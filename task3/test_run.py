import asyncio
from fetcher import fetch_sequential, fetch_parallel

async def main():
    phone = "1234567890"

    print("Running sequential...")
    seq = await fetch_sequential(phone)
    print("Time:", seq.fetch_time_ms)

    print("\nRunning parallel...")
    par = await fetch_parallel(phone)
    print("Time:", par.fetch_time_ms)

asyncio.run(main())