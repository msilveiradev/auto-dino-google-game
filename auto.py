import pyautogui
import time

time.sleep(2)      
pyautogui.press('space')
while True:   
    x, y = pyautogui.position()     
    color = pyautogui.pixel(x, y)       
    if(color[0] > 50):
        pyautogui.press('space')
