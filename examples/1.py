import pyautogui
import time

# Открываем графическое приложение Paint
pyautogui.hotkey('win', 'r')  # открываем "Выполнить"
pyautogui.typewrite('mspaint')  # запускаем Paint
pyautogui.press('enter')
time.sleep(2)  # ждем, пока Paint загрузится

# Рисуем простую фигуру (например, квадрат)
pyautogui.moveTo(300, 300)  # перемещаем курсор в начальное положение
pyautogui.dragTo(400, 400, duration=1)  # рисуем квадрат

# Сохраняем изображение
pyautogui.hotkey('ctrl', 's')  # вызываем окно сохранения
time.sleep(1)
pyautogui.typewrite('square.png')  # указываем имя файла
pyautogui.press('enter')  # сохраняем файл

# Этот пример демонстрирует возможность использования PyAutoGUI для управления графическими приложениями и выполнения действий на основе координат на экране. PyAutoGUI позволяет автоматизировать процессы рисования, редактирования и сохранения изображений.