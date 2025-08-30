import threading
import time
from typing import Optional

import pynput


is_to_click = False


def keyboard_click(keyboard: pynput.keyboard.Controller, key: str):
    keyboard.press(key)
    keyboard.release(key)


def mouse_click(mouse: pynput.mouse.Controller, button: str = 'lmb'):
    _button = pynput.mouse.Button.left
    if button == 'rmb':
        _button = pynput.mouse.Button.right
    mouse.press(_button)
    time.sleep(0.03)
    mouse.release(_button)


def click_button(listener: Optional[pynput.keyboard.Listener] = None,
                 button: str = 'lmb'):
    if len(button) > 1:
        controller = pynput.mouse.Controller()
        controller_action = mouse_click
    else:
        controller = pynput.keyboard.Controller()
        controller_action = keyboard_click

    clicks_interval_in_secs = 0.03
    while True:
        if not is_to_click:
            time.sleep(clicks_interval_in_secs)
            continue
        controller_action(controller, button)
        time.sleep(clicks_interval_in_secs)
    pynput.keyboard.Listener.stop(listener)


def on_press(key):
    global is_to_click
    try:
        key_char = key.char
        if key.char == 'b':
            is_to_click = not is_to_click
    except AttributeError:
        ...


def main():
    listener = pynput.keyboard.Listener(on_press=on_press)
    listener.start()
    threading.Thread(target=click_button,
                     kwargs={'listener': listener,
                             'button': 'lmb', },
                     daemon=False).start()
    # With join() main algorithm will wait until listener thread are exit, else it will run further.
    listener.join()


if __name__ == '__main__':
    main()
