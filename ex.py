import asyncio
from claude_code_sdk import query

async def main():
    async for message in query(
        prompt="Find and fix the bug in auth.py",
    ):
        print(message)  


asyncio.run(main())