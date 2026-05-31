 import os
import sys
import asyncio

# Tell Mwalimu we're on Render
os.environ['RENDER'] = 'true'

# Import and run
from mwalimu_x import MwalimuX

async def main():
    mwalimu = MwalimuX()
    await mwalimu.run_forever()

if __name__ == "__main__":
    asyncio.run(main())
