import evdev
import evdev.ecodes as codes

import csv

import virtual_gamepad


input_definitions_csv = open('./input-definitions.csv', 'r')
reader = csv.reader(input_definitions_csv)
input_definitions = list(reader)
print(input_definitions)

sample_stick = input_definitions[13]
sample_trigger = input_definitions[11]
sample_pad = input_definitions[17]

virtual_pad = virtual_gamepad.virtual_gamepad(int(sample_stick[3]), int(sample_stick[4]), int(sample_pad[3]), int(sample_pad[4]), int(sample_trigger[3]), int(sample_trigger[4]))

device = evdev.InputDevice('/dev/input/event13')
print(device)

# device /dev/input/event1, name "USB Keyboard", phys "usb-0000:00:12.1-2/input0"

def handle_input(event):
    global input_definitions

    if event.type == codes.EV_KEY or event.type == codes.EV_ABS:
        # print(event.code)
        # print("done")

        # if event.code == 1:
        #     print(event.value)

        if event.code == int(input_definitions[0][1]):
            virtual_pad.set_button_state(codes.BTN_SOUTH, event.value)
            print("A button pressed")
        elif event.code == int(input_definitions[1][1]):
            virtual_pad.set_button_state(codes.BTN_EAST, event.value)
            print("B button pressed")
        elif event.code == int(input_definitions[2][1]):
            virtual_pad.set_button_state(codes.BTN_WEST, event.value)
            print("X button pressed")
        elif event.code == int(input_definitions[3][1]):
            virtual_pad.set_button_state(codes.BTN_NORTH, event.value)
            print("Y button pressed")
        elif event.code == int(input_definitions[4][1]):
            virtual_pad.set_button_state(codes.BTN_TR, event.value)
            print("right bumper pressed")
        elif event.code == int(input_definitions[5][1]):
            virtual_pad.set_button_state(codes.BTN_TL, event.value)
            print("left bumper pressed")
        elif event.code == int(input_definitions[6][1]):
            virtual_pad.set_button_state(codes.BTN_THUMBR, event.value)
            print("right stick pressed")
        elif event.code == int(input_definitions[7][1]):
            virtual_pad.set_button_state(codes.BTN_THUMBL, event.value)
            print("left stick pressed")
        elif event.code == int(input_definitions[8][1]):
            virtual_pad.set_button_state(codes.BTN_START, event.value)
            print("start button pressed")
        elif event.code == int(input_definitions[9][1]):
            virtual_pad.set_button_state(codes.BTN_SELECT, event.value)
            print("select button pressed")
        elif event.code == int(input_definitions[10][1]):
            virtual_pad.set_button_state(codes.BTN_MODE, event.value)
            print("home button pressed")

        elif event.code == int(input_definitions[11][1]):
            virtual_pad.set_axis_state(codes.ABS_RZ, event.value)
        elif event.code == int(input_definitions[12][1]):
            virtual_pad.set_axis_state(codes.ABS_Z, event.value)
        elif event.code == int(input_definitions[13][1]):
            virtual_pad.set_axis_state(codes.ABS_RX, event.value)
        elif event.code == int(input_definitions[14][1]):
            virtual_pad.set_axis_state(codes.ABS_RY, event.value)
        elif event.code == int(input_definitions[15][1]):
            virtual_pad.set_axis_state(codes.ABS_X, event.value)
        elif event.code == int(input_definitions[16][1]):
            virtual_pad.set_axis_state(codes.ABS_Y, event.value)
        elif event.code == int(input_definitions[17][1]):
            virtual_pad.set_axis_state(codes.ABS_HAT0X, event.value)
        elif event.code == int(input_definitions[18][1]):
            virtual_pad.set_axis_state(codes.ABS_HAT0Y, event.value)

for event in device.read_loop():

    handle_input(event)
    # if event.type == evdev.ecodes.EV_KEY:
    #     print(evdev.categorize(event))
    # if event.type == evdev.ecodes.EV_ABS:
    #     print()