"""
The main interface to the device
"""
import time  # Because python is synchronous by default, time.sleep is a good general purpose pause tool

import pyautogui
import pytesseract
import win32api
import win32con
import win32ui

SCREEN_WIDTH, SCREEN_HEIGHT = pyautogui.size()

print(f"Screen resolution: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")

# Slam the mouse into the top left corner to trigger the failsafe
pyautogui.FAILSAFE = True


def get_heading():
    center_x = SCREEN_WIDTH / 2

    x_size = 300
    y_size = 25

    y_offset = 25
    x_offset = x_size / 2

    crop_region = (int(center_x - x_offset), int(y_offset), int(x_size), int(y_size))
    screenshot = pyautogui.screenshot(region=crop_region)
    screenshot.save('tmp/heading.png')

    text = pytesseract.image_to_string(screenshot)
    print(text)


def get_foreground_window_title():
    # WARNING: This code sometimes throws an exception saying
    # "win32ui.error: No window is in the foreground."
    # which is total nonsense. My function doesn't fail that way.
    return win32ui.GetForegroundWindow().GetWindowText()


def focus_game():
    planet = pyautogui.getWindowsWithTitle("Planet")[0]
    active_window = get_foreground_window_title()
    if 'Planet' not in active_window:
        planet.activate()


def move_mouse_relative(delta_x, delta_y):
    win32api.mouse_event(win32con.MOUSEEVENTF_MOVE, delta_x, delta_y, 0, 0)


def rotate(degrees, direction):
    step_size = 24
    if direction == 'left':
        step_size = -step_size

    for _ in range(degrees):
        move_mouse_relative(step_size, 0)


def rotate_left(degrees):
    rotate(degrees, 'left')


def rotate_right(degrees):
    rotate(degrees, 'right')


def turn_north():
    heading = get_heading()
    if heading != 'North':
        rotate_left(90)


def main():
    # code to interact with the device
    try:
        while True:
            focus_game()
            # Print current mouse coordinates
            current_x, current_y = pyautogui.position()
            print(f'Current X: {current_x}, Current Y: {current_y}')
            turn_north()
            time.sleep(2)
    except pyautogui.FailSafeException:
        print("Fail Safe Engaged")


if __name__ == '__main__':
    main()
