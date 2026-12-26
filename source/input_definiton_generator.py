import evdev
import time
from pathlib import Path

device = evdev.InputDevice('/dev/input/event257')
print(device)
print(device.name)

path = device.name + "-input-definitions.csv"

print("writing to " + path)

file = open(str(Path(__file__).resolve().parent) + "/" + path, "w")

used_codes = []

axis_info = device.capabilities(absinfo=True)[3]
# print(axis_info)

useful_axis_info = dict()
for axis in axis_info:
    useful_axis_info[axis[0]] = axis[1]
# print(useful_axis_info)

##dont use this
# def get_next_input(name, bound=0):
#     waiting = True
#     biggest_axis = None
#     biggest_axis_value = None
#     while waiting:
#         time.sleep(0.1)
#         for event in device.read_loop():
#             if (event.code in used_codes):
#                 continue
#             if abs(event.value - 32767) < 5000:
#                 continue
#             if event.type == evdev.ecodes.EV_KEY and event.value == 1 and event.code not in used_codes:
#                 print("boo ya")
#                 file.write(name + "," + str(event.code) + "\n")
#                 used_codes.append(event.code)
#                 waiting = False
#                 break
#             elif event.type == evdev.ecodes.EV_ABS and event.code not in used_codes:
#                 magnitude = abs(event.value)
#                 if biggest_axis == None or magnitude > biggest_axis_value:
#                     biggest_axis = event.code
#                     biggest_axis_value = event.value
#                     print("dawg")
#         if biggest_axis != None:
#             print("dawg2")
#             file.write(name + "," + str(biggest_axis) + "\n")
#             used_codes.append(biggest_axis)
#             waiting = False

def get_next_input(name):
    waiting = True
    while waiting:
        time.sleep(0.1)
        for event in device.read_loop():
            if (event.code in used_codes):
                # file.write(name + ",0,0,0,0" + "\n")
                waiting = False
                continue
            if event.type == evdev.ecodes.EV_KEY and event.value == 1 and event.code not in used_codes:
                print("boo ya")
                file.write(name + "," + str(event.code) + ",KEY,0,1" + "\n")
                used_codes.append(event.code)
                waiting = False
                break
            else:
                if (event.code in used_codes):
                    continue
                
                if event.type != evdev.ecodes.EV_ABS:
                    continue

                min = useful_axis_info[event.code].min
                max = useful_axis_info[event.code].max
                mid = (max + min) / 2
                bound = (mid + max) / 2

                if abs(event.value) > bound :
                    print("boo ya")
                    file.write(name + "," + str(event.code) + ",ABS," + str(min) + "," + str(max) + "\n")
                    used_codes.append(event.code)
                    waiting = False
                    break


def get_next_key(name):
    waiting = True
    while waiting:
        time.sleep(0.1)
        for event in device.read_loop():
            if event.type == evdev.ecodes.EV_KEY and event.value == 1 and event.code not in used_codes:
                print("boo ya")
                file.write(name + "," + str(event.code) + "\n")
                used_codes.append(event.code)
                waiting = False
                break

def get_next_axis(name):
    waiting = True
    while waiting:
        time.sleep(1)
        for event in device.read_loop():
            if (event.code in used_codes):
                continue
            
            if event.type != evdev.ecodes.EV_ABS:
                continue

            min = useful_axis_info[event.code].min
            max = useful_axis_info[event.code].max
            mid = (max + min) / 2
            bound = (mid + max) / 2

            if abs(event.value) > bound :
                print("boo ya")
                file.write(name + "," + str(event.code) + "\n")
                used_codes.append(event.code)
                waiting = False
                break


# get_next_axis("dfs", 64000)
# get_next_axis("bru", 1000)
# get_next_axis("dude", 0.5)

print("you can press the same button a second time to skip")
print("press the A button")
get_next_input("A_BTN")

print("press the B button")
get_next_input("B_BTN")

print("press the X button")
get_next_input("X_BTN")

print("press the Y button")
get_next_input("Y_BTN")

print("press the right bumper")
get_next_input("R_BUMP")

print("press the left bumper")
get_next_input("L_BUMP")

print("press the right stick")
get_next_input("R_STICK")

print("press the left stick")
get_next_input("L_STICK")

print("press the start button")
get_next_input("START_BTN")

print("press the select button")
get_next_input("SELECT_BTN")

print("press the home button")
get_next_input("HOME_BTN")

print("press the right trigger")
get_next_input("R_TRIG")

print("press the left trigger")
get_next_input("L_TRIG")

print("push the right joystick right")
get_next_input("R_X_STICK")

print("push the right joystick down")
get_next_input("R_Y_STICK")

print("push the left joystick right")
get_next_input("L_X_STICK")

print("push the left joystick down")
get_next_input("L_Y_STICK")

print("press the right dpad arrow")
get_next_input("X_PAD")

print("press the down dpad arrow")
get_next_input("Y_PAD")
