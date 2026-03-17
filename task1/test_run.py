import asyncio
from handler import handle_message

async def main():
    res = await handle_message(
        "My internet is not working",
        "cust1",
        "chat"
    )
    print(res)

asyncio.run(main())