import asyncio

from websockets import ConnectionClosed
from websockets.asyncio.server import serve

image_client = None
usage_client = None


async def hello(websocket):
    global image_client
    global usage_client
async def hello(websocket):
    global image_client, usage_client

    try:
        async for data in websocket:
            print(data)
            if data == "image":
                image_client = websocket
            elif data == "usage":
                usage_client = websocket
            elif websocket is image_client and usage_client is not None:
                try:
                    await usage_client.send(data)
                except ConnectionClosed:
                    print("issue sending data to usage")
                    if usage_client is not websocket:
                        usage_client = None
    except ConnectionClosed:
        print("issue receiving data")
    finally:
        if image_client is websocket:
            image_client = None
        if usage_client is websocket:
            usage_client = None

async def main():
    server = await serve(hello, "localhost", 25000)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())