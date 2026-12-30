import evdev
import evdev.ecodes as codes
import os
import threading
import time

import virtual_gamepad

from selectors import DefaultSelector, EVENT_READ

import csv

import virtual_gamepad
import websocket_commands

class physical_gamepad:
    def __init__(self, device, input_definitions):
        self.device = device
        self.input_definitions = input_definitions
        self.path = self.device.path


def get_input_definitions(name):
    input_definitions_csv = open('./' + name + '-input-definitions.csv', 'r')
    reader = csv.reader(input_definitions_csv)
    return list(reader)

selector = DefaultSelector()
def register_selector(reset=False):

    global selector
    if reset:
        selector = DefaultSelector()
    for gamepad in gamepads:
        try:
            selector.register(gamepad.device, EVENT_READ)
        except:
            print("womp womp")

gamepads = []

vpad1 = virtual_gamepad.virtual_gamepad()

vpad2 = virtual_gamepad.virtual_gamepad()

vpad3 = virtual_gamepad.virtual_gamepad()

vpad4 = virtual_gamepad.virtual_gamepad()


def update_devices(init=False):

    while True:
        global target_devices
        target_devices = []

        global gamepads

        all_devices = [evdev.InputDevice(path) for path in evdev.list_devices()]

        print(all_devices)
        for device in all_devices:
            print(device.name, device.phys, device.uniq)

            if device.name == "Twin USB Joystick" and device.phys == "usb-0000:00:14.0-4/input0":
                target_devices.append(device)
            if device.name == "Xbox Wireless Controller" and device.phys == "0c:ef:15:be:f3:be" and device.uniq == "40:b8:0a:62:88:17":
                target_devices.append(device)

        for device in target_devices:
            new_gamepad = physical_gamepad(device, get_input_definitions(device.name))
            legit = True
            for gamepad in gamepads:
                if device.path == gamepad.path:
                    print("device already added")
                    legit = False
                    break
            if legit: 
                gamepads.append(new_gamepad)

        print(target_devices)
        # vpad1 = virtual_gamepad.virtual_gamepad(int(gamepads[0].input_definitions[13][3]), int(gamepads[0].input_definitions[13][4]), int(gamepads[0].input_definitions[17][3]), int(gamepads[0].input_definitions[17][4]), int(gamepads[0].input_definitions[11][3]), int(gamepads[0].input_definitions[11][4]))
        vpad1.stick_min = int(gamepads[0].input_definitions[13][3])
        vpad1.stick_max = int(gamepads[0].input_definitions[13][4])
        vpad1.trigger_min = int(gamepads[0].input_definitions[11][3])
        vpad1.trigger_max = int(gamepads[0].input_definitions[11][4])
        vpad1.pad_min = int(gamepads[0].input_definitions[17][3])
        vpad1.pad_max = int(gamepads[0].input_definitions[17][4])

        vpad1.device_path = gamepads[0].device.path
        vpad1.update_parameters()
        if len(gamepads) > 1:
            vpad2.stick_min = int(gamepads[1].input_definitions[13][3])
            vpad2.stick_max = int(gamepads[1].input_definitions[13][4])
            vpad2.trigger_min = int(gamepads[1].input_definitions[11][3])
            vpad2.trigger_max = int(gamepads[1].input_definitions[11][4])
            vpad2.pad_min = int(gamepads[1].input_definitions[17][3])
            vpad2.pad_max = int(gamepads[1].input_definitions[17][4])

            vpad2.device_path = gamepads[1].device.path
            vpad2.update_parameters()
        if len(gamepads) > 2:
            vpad3.stick_min = int(gamepads[2].input_definitions[13][3])
            vpad3.stick_max = int(gamepads[2].input_definitions[13][4])
            vpad3.trigger_min = int(gamepads[2].input_definitions[11][3])
            vpad3.trigger_max = int(gamepads[2].input_definitions[11][4])
            vpad3.pad_min = int(gamepads[2].input_definitions[17][3])
            vpad3.pad_max = int(gamepads[2].input_definitions[17][4])

            vpad3.device_path = gamepads[2].device.path
            vpad3.update_parameters()
        if len(gamepads) > 3:

            vpad4.stick_min = int(gamepads[3].input_definitions[13][3])
            vpad4.stick_max = int(gamepads[3].input_definitions[13][4])
            vpad4.trigger_min = int(gamepads[3].input_definitions[11][3])
            vpad4.trigger_max = int(gamepads[3].input_definitions[11][4])
            vpad4.pad_min = int(gamepads[3].input_definitions[17][3])
            vpad4.pad_max = int(gamepads[3].input_definitions[17][4])

            vpad4.device_path = gamepads[3].device.path
            vpad4.update_parameters()
        
        register_selector()
        if init:
            break
        if stop_event.wait(1):
            break
update_devices(True)
register_selector()

stop_event = threading.Event()
worker = threading.Thread(target=update_devices, args=(), daemon=True)
worker.start()

websocket_commands.connect_socket()


def handle_output(device, event_code, event_value, event_type):
    print("handling output")
    print(device)
    vpad = None
    if device == 0:
        vpad = vpad1
    elif device == 1:
        vpad = vpad2

    if event_type == codes.EV_KEY:
        vpad.set_button_state(event_code, event_value)
    if event_type == codes.EV_ABS:
        vpad.set_axis_state(event_code, event_value)
    

while True:
    # print('looping')
    for key, mask in selector.select():
        device = key.fileobj
        print(device)
        # if not os.path.exists(device.path):
        #     print("uhh ohh")
        #     print(gamepads)
        #     for pad in gamepads:
        #         if pad.device.path == device.path:
        #             gamepads.remove(pad)
        #             break
        #     register_selector()
        #     break
        try:
            for event in device.read():
                if event.type == codes.EV_KEY or event.type == codes.EV_ABS:
                    print(event)
                    print(device.name)
                    # print(device.path)
                    gamepad = -1
                    if gamepads[0].path == device.path:
                        gamepad = 0
                    elif gamepads[1].path == device.path:
                        gamepad = 1
                    elif gamepads[2].path == device.path:
                        gamepad = 2
                    elif gamepads[3].path == device.path:
                        gamepad = 3
                    print(gamepad)


                    if event.code == int(gamepads[gamepad].input_definitions[0][1]):
                        handle_output(gamepad, codes.BTN_SOUTH, event.value, codes.EV_KEY)
                        print("A button pressed")
                        if event.value == 1:
                            websocket_commands.move_forward()
                    elif event.code == int(gamepads[gamepad].input_definitions[1][1]):
                        handle_output(gamepad, codes.BTN_EAST, event.value, codes.EV_KEY)
                        print("B button pressed")
                        if event.value == 1:
                            websocket_commands.move_backward()
                    elif event.code == int(gamepads[gamepad].input_definitions[2][1]):
                        handle_output(gamepad, codes.BTN_WEST, event.value, codes.EV_KEY)
                        print("X button pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[3][1]):
                        handle_output(gamepad, codes.BTN_NORTH, event.value, codes.EV_KEY)
                        print("Y button pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[4][1]):
                        handle_output(gamepad, codes.BTN_TR, event.value, codes.EV_KEY)
                        print("right bumper pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[5][1]):
                        handle_output(gamepad, codes.BTN_TL, event.value, codes.EV_KEY)
                        print("left bumper pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[6][1]):
                        handle_output(gamepad, codes.BTN_THUMBR, event.value, codes.EV_KEY)
                        print("right stick pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[7][1]):
                        handle_output(gamepad, codes.BTN_THUMBL, event.value, codes.EV_KEY)
                        print("left stick pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[8][1]):
                        handle_output(gamepad, codes.BTN_START, event.value, codes.EV_KEY)
                        print("start button pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[9][1]):
                        handle_output(gamepad, codes.BTN_SELECT, event.value, codes.EV_KEY)
                        print("select button pressed")
                    elif event.code == int(gamepads[gamepad].input_definitions[10][1]):
                        handle_output(gamepad, codes.BTN_MODE, event.value, codes.EV_KEY)
                        print("home button pressed")
                        if event.value == 1:
                            websocket_commands.home()

                    elif event.code == int(gamepads[gamepad].input_definitions[11][1]):
                        handle_output(gamepad, codes.ABS_RZ, event.value, codes.EV_ABS)
                        print("right trigger moved")
                    elif event.code == int(gamepads[gamepad].input_definitions[12][1]):
                        handle_output(gamepad, codes.ABS_Z, event.value, codes.EV_ABS)
                        print("left trigger moved")
                    elif event.code == int(gamepads[gamepad].input_definitions[13][1]):
                        handle_output(gamepad, codes.ABS_RX, event.value, codes.EV_ABS)
                        print("right stick X moved")
                    elif event.code == int(gamepads[gamepad].input_definitions[14][1]):
                        handle_output(gamepad, codes.ABS_RY, event.value, codes.EV_ABS)
                        print("right stick Y moved")
                    elif event.code == int(gamepads[gamepad].input_definitions[15][1]):
                        handle_output(gamepad, codes.ABS_X, event.value, codes.EV_ABS)
                        print("left stick X moved")
                        if event.value > gamepads[gamepad].stick_max / 2:
                            # websocket_commands.move_right()
                            print("right")
                        if event.value < gamepad[gamepad].stick_min /2:
                            # websocket_commands.move_left()
                            print("left")
                    elif event.code == int(gamepads[gamepad].input_definitions[16][1]):
                        handle_output(gamepad, codes.ABS_Y, event.value, codes.EV_ABS)
                        print("left stick Y moved")
                        if event.value > gamepads[gamepad].stick_max / 2:
                            # websocket_commands.move_down()
                            print("down")
                        if event.value < gamepad[gamepad].stick_min /2:
                            # websocket_commands.move_up()
                            print("up")
                    elif event.code == int(gamepads[gamepad].input_definitions[17][1]):
                        handle_output(gamepad, codes.ABS_HAT0X, event.value, codes.EV_ABS)
                        print("d-pad X moved")
                    elif event.code == int(gamepads[gamepad].input_definitions[18][1]):
                        handle_output(gamepad, codes.ABS_HAT0Y, event.value, codes.EV_ABS)
                        print("d-pad Y moved")
        except:
            for pad in gamepads:
                if pad.device.path == device.path:
                    gamepads.remove(pad)
            register_selector(True)
