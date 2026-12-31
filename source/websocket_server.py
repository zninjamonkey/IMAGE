import asyncio

from websockets.asyncio.server import serve

image_client = None
usage_client = None


async def hello(websocket):
    global image_client
    global usage_client
    while True:
        data = await websocket.recv()
        print(data)
        if data == "image":
            image_client = websocket
        elif data == "usage":
            usage_client = websocket
        elif websocket == image_client:
            if usage_client != None:
                await usage_client.send(data)
        

async def main():
    server = await serve(hello, "localhost", 25000)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())