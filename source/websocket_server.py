import asyncio

from websockets.asyncio.server import serve

image_client = None
usage_client = None


async def hello(websocket):
    global image_client
    global usage_client
    while True:
        try:
            data = await websocket.recv()
            print(data)
            if data == "image":
                image_client = websocket
            elif data == "usage":
                usage_client = websocket
            elif websocket == image_client:
                if usage_client != None:
                    try:
                        await usage_client.send(data)
                    except:
                        print("issue sending data to usage")
                        usage_client = None
        except:
            print("issue recieving data")
            usage_client = None
        

async def main():
    server = await serve(hello, "localhost", 25000)
    await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())