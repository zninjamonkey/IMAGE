import time

import evdev
import evdev.ecodes as codes


class virtual_gamepad:

    instances = 0


    def __init__(self, stick_min=1, stick_max=2, pad_min=1, pad_max=2, trigger_min=1, trigger_max=2):

        virtual_gamepad.instances += 1
        
        self.stick_min, self.stick_max = stick_min, stick_max
        self.pad_min, self.pad_max = pad_min, pad_max
        self.trigger_min, self.trigger_max = trigger_min, trigger_max
        
        self.stick_scale_factor = (32767*2) / (stick_max-stick_min)
        self.trigger_scale_factor = (1023) / (trigger_max-trigger_min)
        self.pad_scale_factor = (2) / (pad_max-pad_min)

        self.stick_offset = (stick_max * self.stick_scale_factor) - 32767
        self.trigger_offset = (trigger_max * self.trigger_scale_factor) - 1023
        self.pad_offset = (pad_max * self.pad_scale_factor) - 1

        self.device_path = None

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

            codes.EV_ABS : [(codes.ABS_X, evdev.AbsInfo(value=0, min=-32768, max=32767, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_Y, evdev.AbsInfo(value=0, min=-32767, max=32767, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RX, evdev.AbsInfo(value=0, min=-32767, max=32767, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RY, evdev.AbsInfo(value=0, min=-32767, max=32767, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_Z, evdev.AbsInfo(value=0, min=0, max=1023, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_RZ, evdev.AbsInfo(value=0, min=0, max=1023, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_HAT0X, evdev.AbsInfo(value=0, min=-1, max=1, fuzz=0, flat=0, resolution=0)),
                            (codes.ABS_HAT0Y, evdev.AbsInfo(value=0, min=-1, max=1, fuzz=0, flat=0, resolution=0))
                            ]
        }

        self.uinput = evdev.UInput(
            self.events,
            name="IMAGE Virtual Controller " + str(virtual_gamepad.instances),
            vendor=0x045E,
            product=0x0B12,
            version=0x0500,
            bustype=codes.BUS_USB,
        )

    def update_parameters(self):
        self.stick_scale_factor = (32767*2) / (self.stick_max-self.stick_min)
        self.trigger_scale_factor = (1023) / (self.trigger_max-self.trigger_min)
        self.pad_scale_factor = (2) / (self.pad_max-self.pad_min)

        self.stick_offset = (self.stick_max * self.stick_scale_factor) - 32767
        self.trigger_offset = (self.trigger_max * self.trigger_scale_factor) - 1023
        self.pad_offset = (self.pad_max * self.pad_scale_factor) - 1

    def set_button_state(self, button, value):
        self.uinput.write(codes.EV_KEY, button, value)
        self.uinput.syn()

    def set_axis_state(self, axis, value):
        if axis == codes.ABS_X or axis == codes.ABS_Y or axis == codes.ABS_RX or axis == codes.ABS_RY:
            scaled_value = int(value * self.stick_scale_factor - self.stick_offset)
        elif axis == codes.ABS_Z or axis == codes.ABS_RZ:
            scaled_value = int(value * self.trigger_scale_factor - self.trigger_offset)
        elif axis == codes.ABS_HAT0X or axis == codes.ABS_HAT0Y:
            scaled_value = int(value * self.pad_scale_factor - self.pad_offset)
        self.uinput.write(codes.EV_ABS, axis, scaled_value)
        self.uinput.syn()

    def is_beyond_stick_threshold(self, value):
        scaled_value = int(value * self.stick_scale_factor - self.stick_offset)
        return scaled_value > 32767/2

    def is_beyond_negative_stick_threshold(self, value):
        scaled_value = int(value * self.stick_scale_factor - self.stick_offset)
        return scaled_value < -32767/2

    def is_in_deadzone(self, value):
        scaled_value = int(value * self.stick_scale_factor - self.stick_offset)
        print(scaled_value)
        return abs(scaled_value) < 32767/5

# uinput.write(codes.EV_KEY, codes.BTN_SOUTH, 1)
# uinput.syn()
# time.sleep(10)
# uinput.write(codes.EV_KEY, codes.BTN_SOUTH, 0)
# uinput.syn()