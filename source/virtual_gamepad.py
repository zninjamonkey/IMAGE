import time

import evdev
import evdev.ecodes as codes


class virtual_gamepad:


    def __init__(self, stick_min, stick_max, pad_min, pad_max, trigger_min, trigger_max):
        self.stick_scale_factor = (32767*2) / (stick_max-stick_min)
        self.trigger_scale_factor = (1024) / (trigger_max-trigger_min)
        self.pad_scale_factor = (2) / (pad_max-pad_min)

        self.stick_offset = (stick_max * self.stick_scale_factor) - 32767
        self.trigger_offset = (trigger_max * self.trigger_scale_factor) - 1024
        self.pad_scale_factor = (pad_max * self.pad_scale_factor) - 1

        self.events = {
            codes.EV_KEY : [codes.BTN_SOUTH, 
                            codes.BTN_EAST, 
                            codes.BTN_WEST, 
                            codes.BTN_NORTH, 
                            codes.BTN_SELECT, 
                            codes.BTN_START, 
                            codes.BTN_MODE, 
                            codes.BTN_TL, 
                            codes.BTN_TR, 
                            codes.BTN_THUMBL, 
                            codes.BTN_THUMBR,
                            # codes.BTN_DPAD_LEFT,
                            # codes.BTN_DPAD_RIGHT,
                            # codes.BTN_DPAD_UP,
                            # codes.BTN_DPAD_DOWN
                            ],

            codes.EV_ABS : [(codes.ABS_X, evdev.AbsInfo(value=0, min=stick_min, max=stick_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_Y, evdev.AbsInfo(value=0, min=stick_min, max=stick_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RX, evdev.AbsInfo(value=0, min=stick_min, max=stick_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RY, evdev.AbsInfo(value=0, min=stick_min, max=stick_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_Z, evdev.AbsInfo(value=0, min=trigger_min, max=trigger_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RZ, evdev.AbsInfo(value=0, min=trigger_min, max=trigger_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_HAT0X, evdev.AbsInfo(value=0, min=pad_min, max=pad_max, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_HAT0Y, evdev.AbsInfo(value=0, min=pad_min, max=pad_max, fuzz=0, flat=0, resolution=0))
                            ]
        }

        self.uinput = evdev.UInput(
            self.events,
            name="Xbox Wireless Controller",
            vendor=0x045E,
            product=0x0B12,
            version=0x0500,
            bustype=codes.BUS_USB,
        )

    def set_button_state(self, button, value):
        self.uinput.write(codes.EV_KEY, button, value)
        self.uinput.syn()

    def set_axis_state(self, axis, value):
        self.uinput.write(codes.EV_ABS, axis, value)
        self.uinput.syn()
# uinput.write(codes.EV_KEY, codes.BTN_SOUTH, 1)
# uinput.syn()
# time.sleep(10)
# uinput.write(codes.EV_KEY, codes.BTN_SOUTH, 0)
# uinput.syn()