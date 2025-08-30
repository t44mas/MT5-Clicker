import time

import pyautogui


def press_button(photo_path):
    try:
        location = pyautogui.locateOnScreen(photo_path, confidence=0.8)
        if location:
            center = pyautogui.center(location)
            pyautogui.click(center)
            print(f"Кнопка {photo_path} найдена и нажата")
            return True
    except pyautogui.ImageNotFoundException:
        print(f"кнопка {photo_path} не найдена")
        time.sleep(1)
        return False
