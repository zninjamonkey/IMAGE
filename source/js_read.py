import evdev
import evdev.ecodes as codes

import csv

import virtual_gamepad




all_devices = [evdev.InputDevice(path) for path in evdev.list_devices()]

emulating_targets = []
input_definitions_array = []

print(all_devices)
for device in all_devices:
    print(device.info)
    print(device.name)
    print(device.path)
    print(device.phys)
    print()
    if device.name == "Twin USB Joystick" and device.phys == "usb-0000:00:14.0-4/input0":
        emulating_targets.append(device)


for device in emulating_targets:
    input_definitions_csv = open('./' + device.name + '-input-definitions.csv', 'r')
    reader = csv.reader(input_definitions_csv)
    input_definitions_array.append(list(reader))
    # print(input_definitions)



sample_stick = input_definitions_array[0][13]
sample_trigger = input_definitions_array[0][11]
sample_pad = input_definitions_array[0][17]

virtual_pad = virtual_gamepad.virtual_gamepad(int(sample_stick[3]), int(sample_stick[4]), int(sample_pad[3]), int(sample_pad[4]), int(sample_trigger[3]), int(sample_trigger[4]))

device = evdev.InputDevice(emulating_targets[0].path)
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
            value = int(event.value * virtual_pad.trigger_scale_factor - virtual_pad.trigger_offset)
            virtual_pad.set_axis_state(codes.ABS_RZ, value)
        elif event.code == int(input_definitions[12][1]):
            value = int(event.value * virtual_pad.trigger_scale_factor - virtual_pad.trigger_offset)
            virtual_pad.set_axis_state(codes.ABS_Z, value)
        elif event.code == int(input_definitions[13][1]):
            value = int(event.value * virtual_pad.stick_scale_factor - virtual_pad.stick_offset)
            virtual_pad.set_axis_state(codes.ABS_RX, value)
        elif event.code == int(input_definitions[14][1]):
            value = int(event.value * virtual_pad.stick_scale_factor - virtual_pad.stick_offset)
            virtual_pad.set_axis_state(codes.ABS_RY, value)
        elif event.code == int(input_definitions[15][1]):
            value = int(event.value * virtual_pad.stick_scale_factor - virtual_pad.stick_offset)
            virtual_pad.set_axis_state(codes.ABS_X, value)
        elif event.code == int(input_definitions[16][1]):
            value = int(event.value * virtual_pad.stick_scale_factor - virtual_pad.stick_offset)
            virtual_pad.set_axis_state(codes.ABS_Y, value)
        elif event.code == int(input_definitions[17][1]):
            value = int(event.value * virtual_pad.pad_scale_factor - virtual_pad.pad_offset)
            virtual_pad.set_axis_state(codes.ABS_HAT0X, value)
        elif event.code == int(input_definitions[18][1]):
            value = int(event.value * virtual_pad.pad_scale_factor - virtual_pad.pad_offset)
            virtual_pad.set_axis_state(codes.ABS_HAT0Y, value)

for event in device.read_loop():

    handle_input(event)
    # if event.type == evdev.ecodes.EV_KEY:
    #     print(evdev.categorize(event))
    # if event.type == evdev.ecodes.EV_ABS:
    #     print()