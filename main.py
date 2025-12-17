import pyautogui
import time
text="start https://haisam10.github.io/freelancer/"

pyautogui.press('win')
pyautogui.write('cmd')
pyautogui.sleep(0.5)
pyautogui.press('enter')
pyautogui.sleep(0.5)
pyautogui.write(text)
pyautogui.press('enter')
time.sleep(5)
pyautogui.hotkey('alt', 'f4')