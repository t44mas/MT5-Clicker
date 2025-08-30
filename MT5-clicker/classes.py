from datetime import datetime, timedelta

import pyautogui
import time
from gui_utils import press_button
from static import start_but_path, gear_options_but_path, load_data_path, path_to_ini_file, file_path, options_but_path, \
    path_to_save_folder
from ini_utils import update_ini
import pyperclip


class MT5Clicker:
    def __init__(self, start_date='2025.01.01', end_date='2025.09.25', time_interval=1, shift=1):
        self.start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
        self.changing_start_date = self.start_date
        self.mid_date = self.changing_start_date
        self.end_date = datetime.strptime(end_date, "%Y-%m-%d").date()
        self.time_interval = time_interval
        self.shift = shift

    def main(self):
        self.loop_of_repeats()

    def loop_of_repeats(self):
        time.sleep(1)
        k = 1
        while self.changing_start_date <= self.end_date:
            self.mid_date = self.changing_start_date + timedelta(days=self.time_interval)
            update_ini(self.changing_start_date, self.mid_date)
            self.one_repeat(
                f'{k:04}_{self.changing_start_date.strftime("%Y_%m_%d")}_{self.mid_date.strftime("%Y_%m_%d")}')
            k += 1
            self.changing_start_date = self.mid_date
        print('Анализ прошел успешно')

    def one_repeat(self, name_of_file):
        time.sleep(2)
        self.set_options()
        time.sleep(1)
        press_button(start_but_path)
        if self.wait_for_start():
            print('Один раз прошел успешно')
        self.save_into_xml(name_of_file)

    def set_options(self):
        press_button(gear_options_but_path)
        time.sleep(1)
        press_button(load_data_path)
        time.sleep(1)
        self.paste_str_in_search(path_to_ini_file)
        time.sleep(1)
        press_button(file_path)
        time.sleep(1)
        pyautogui.press('enter')

    def paste_str_in_search(self, path_to_file):
        pyperclip.copy(path_to_file)
        pyautogui.hotkey('f4')
        print('here')
        time.sleep(1)
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.1)
        pyautogui.press('enter')
        time.sleep(0.1)

    def wait_for_start(self, delay=1):
        while True:
            try:
                location = pyautogui.locateOnScreen(start_but_path, confidence=0.9)
                if location:
                    print(f'location: {location} ')
                    center = pyautogui.center(location)
                    print('Кпопка start найденна')
                    return True
            except pyautogui.ImageNotFoundException:
                print(f"кнопка не найдена")
                time.sleep(1)

    def save_into_xml(self, name_of_file):
        pyperclip.copy(name_of_file)
        pyautogui.moveRel(0, -100, duration=0)
        pyautogui.click(button='right')
        pyautogui.press('up', presses=7, interval=0.1)
        pyautogui.press('enter')
        time.sleep(1)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        self.paste_str_in_search(path_to_save_folder)
        time.sleep(1)
        pyautogui.press('enter')
        pyautogui.press('enter')
        pyautogui.press('enter')
        pyautogui.press('enter')
        time.sleep(2)
        pyautogui.hotkey('alt', 'f4')
        time.sleep(1)
        press_button(options_but_path)
