import asyncio

from websockets.asyncio.server import serve


async def hello(websocket):
    while True:
        data = await websocket.recv()

        print(data)

async def main():
    server = await serve(hello, "localhost", 25000)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())