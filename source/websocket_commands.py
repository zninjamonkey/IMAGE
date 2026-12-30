from websockets.sync.client import connect

def hello():
    uri = "ws://localhost:25000"
    with connect(uri) as websocket:
        name = input("What's your name? ")

        websocket.send(name)
        print(f">>> {name}")

        greeting = websocket.recv()
        print(f"<<< {greeting}")
