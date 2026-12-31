from websockets.sync.client import connect

def connect_socket():
    global websocket
    uri = "ws://localhost:25000"
    websocket = connect(uri)
    websocket.send("image")

def close_socket():
    global websocket
    websocket.close()
    websocket = None

def hello():
    global websocket
    if websocket != None:
        name = input("What's your name? ")

        websocket.send(name)
        print(f">>> {name}")

        greeting = websocket.recv()
        print(f"<<< {greeting}")
    else:
        print("socket not connected")

def move_forward():
    websocket.send("f")

def move_backward():
    websocket.send("b")

def move_up():
    websocket.send("u")

def move_down():
    websocket.send("d")

def move_right():
    websocket.send("r")

def move_left():
    websocket.send("l")

def home():
    websocket.send("h")