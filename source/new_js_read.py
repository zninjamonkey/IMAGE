import queue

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
    

command_queue = queue.Queue()


def websocket_worker(cmd_queue):
    while True:
        action = cmd_queue.get()
        try:
            action()
        except Exception as err:
            print(f"WebSocket action failed: {err}")
        finally:
            cmd_queue.task_done()


threading.Thread(target=websocket_worker, args=(command_queue,), daemon=True).start()


def build_input_map(pad):
    defs = pad.input_definitions
    return {
        int(defs[0][1]): (codes.BTN_SOUTH, codes.EV_KEY, "A button", websocket_commands.move_forward),
        int(defs[1][1]): (codes.BTN_EAST, codes.EV_KEY, "B button", websocket_commands.move_backward),
        int(defs[2][1]): (codes.BTN_WEST, codes.EV_KEY, "X button", None),
        int(defs[3][1]): (codes.BTN_NORTH, codes.EV_KEY, "Y button", None),
        int(defs[4][1]): (codes.BTN_TR, codes.EV_KEY, "right bumper", None),
        int(defs[5][1]): (codes.BTN_TL, codes.EV_KEY, "left bumper", None),
        int(defs[6][1]): (codes.BTN_THUMBR, codes.EV_KEY, "right stick", None),
        int(defs[7][1]): (codes.BTN_THUMBL, codes.EV_KEY, "left stick", None),
        int(defs[8][1]): (codes.BTN_START, codes.EV_KEY, "start button", None),
        int(defs[9][1]): (codes.BTN_SELECT, codes.EV_KEY, "select button", None),
        int(defs[10][1]): (codes.BTN_MODE, codes.EV_KEY, "home button", websocket_commands.home),
        int(defs[11][1]): (codes.ABS_RZ, codes.EV_ABS, "right trigger", None),
        int(defs[12][1]): (codes.ABS_Z, codes.EV_ABS, "left trigger", None),
        int(defs[13][1]): (codes.ABS_RX, codes.EV_ABS, "right stick X", None),
        int(defs[14][1]): (codes.ABS_RY, codes.EV_ABS, "right stick Y", None),
        int(defs[15][1]): (codes.ABS_X, codes.EV_ABS, "left stick X", None),
        int(defs[16][1]): (codes.ABS_Y, codes.EV_ABS, "left stick Y", None),
        int(defs[17][1]): (codes.ABS_HAT0X, codes.EV_ABS, "d-pad X", None),
        int(defs[18][1]): (codes.ABS_HAT0Y, codes.EV_ABS, "d-pad Y", None),
    }                                                                                                                   

def get_vpad(gamepad_idx):
    if gamepad_idx == 0:
        return vpad1
    if gamepad_idx == 1:
        return vpad2
    return None

def rebuild_device_tables(pads):
    by_path = {}
    idx_by_path = {}
    maps_by_path = {}
    for idx, pad in enumerate(pads):
        by_path[pad.path] = pad
        idx_by_path[pad.path] = idx
        maps_by_path[pad.path] = build_input_map(pad)
    return by_path, idx_by_path, maps_by_path


pads_by_path, idx_by_path, maps_by_path = rebuild_device_tables(gamepads)

while True:
    for key, mask in selector.select():
        device = key.fileobj
        pad = pads_by_path.get(device.path)
        gamepad_idx = idx_by_path.get(device.path)
        input_map = maps_by_path.get(device.path)
        if pad is None or gamepad_idx is None or input_map is None:
            continue

        vpad = get_vpad(gamepad_idx)

        try:
            for event in device.read():
                if event.type not in (codes.EV_KEY, codes.EV_ABS):
                    continue

                mapping = input_map.get(event.code)
                if mapping is None:
                    continue

                out_code, out_type, label, on_press = mapping
                handle_output(gamepad_idx, out_code, event.value, out_type)

                if out_type == codes.EV_KEY and event.value == 1 and on_press is not None:
                    command_queue.put(on_press)
                elif vpad is not None and out_code == codes.ABS_X:
                    if vpad.is_beyond_stick_threshold(event.value):
                        command_queue.put(websocket_commands.move_right)
                    elif vpad.is_beyond_negative_stick_threshold(event.value):
                        command_queue.put(websocket_commands.move_left)
                elif vpad is not None and out_code == codes.ABS_Y:
                    if vpad.is_beyond_stick_threshold(event.value):
                        command_queue.put(websocket_commands.move_down)
                    elif vpad.is_beyond_negative_stick_threshold(event.value):
                        command_queue.put(websocket_commands.move_up)
        except OSError:
            if pad in gamepads:
                gamepads.remove(pad)
            register_selector(True)
            pads_by_path, idx_by_path, maps_by_path = rebuild_device_tables(gamepads)