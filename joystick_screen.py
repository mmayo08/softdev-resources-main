from kivy.animation import Animation
from kivy.uix.screenmanager import Screen
from kivy.core.window import Window
from kivy.clock import Clock

from pidev.kivy.ImageButton import ImageButton
from pidev.Joystick import Joystick

import pygame

try:
    joy = Joystick(0, False)
except pygame.error as e:
    print("No joystick connected, please connect and try again.")


class JoystickScreen(Screen):
    def on_enter(self):
        # TODO: Schedule joy_update to run every 0.05 seconds
        if joy:
            self._event = Clock.schedule_interval(self.joy_update, 0.05)
        print("Call to on_enter from JoystickScreen")

    def on_leave(self):
        # TODO: Unschedule joy_update so it stops running
        if hasattr(self, "_event"):
            self._event.cancel()
        print("Call to on_leave from JoystickScreen")

    def joy_update(self, dt=None):
        # TODO: Find the Joystick source code in your pidev folder or below
        #  Joystick source code: https://github.com/dpengineering/RaspberryPiCommon/blob/master/pidev/Joystick.py
        # TODO: Get joystick x and y values
        x_val = joy.get_axis('x')
        y_val = joy.get_axis('y')
        # TODO: Update x and y labels with joystick values
        self.ids.x_label.text = f"X: {x_val:.2f}"
        self.ids.y_label.text = f"Y: {y_val:.2f}"
        # TODO: Move ImageButton based on joystick input
        new_x = 0.5 + (x_val * 0.3)
        new_y = 0.5 + (y_val * 0.3)
        self.ids.joystick_button.pos_hint = {'center_x': new_x, 'center_y': new_y}
        # TODO: Call update_buttons_clicked()
        self.update_buttons_clicked()
        print("Call to joy_update from JoystickScreen")

    def update_buttons_clicked(self):
        if not joy:
            return

        # TODO: Find which buttons are pressed (0–9)
        pressed = []
        for i in range(10):
            if joy.get_button_state(i):
                pressed.append(str(i))
        if pressed:
            self.ids.pressed_label.text = "Pressed: " + ", ".join(pressed)
        else:
            self.ids.pressed_label.text = "No Buttons Pressed"


        # TODO: Update corresponding label
        #       (show pressed numbers or 'No Buttons Pressed')

        print("Call to check_buttons_clicked from JoystickScreen")

    def switch_screen_main(self):
        # TODO: Animate the ImageButton before switching back to main screen
        btn = self.ids.joystick_button
        anim = Animation(size_hint=(0.7, 0.7), duration=0.1) + \
               Animation(size_hint=(0.6, 0.6), duration=0.1)
        anim.bind(on_complete=lambda *args: setattr(self.manager, "current", "main"))
        anim.start(btn)

        print("Call to switch_screen_main from JoystickScreen")
