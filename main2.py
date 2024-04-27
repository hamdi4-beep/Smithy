import time

import pyautogui

PLANET = pyautogui.getWindowsWithTitle("Planet")[0]

while True:
    # Switch to Excel
    PLANET.activate()

    time.sleep(1)
