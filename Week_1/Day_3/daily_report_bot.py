import pyautogui as p
import time
from datetime import datetime
import pyperclip
import os

current_datetime = datetime.now()
date_time_text = current_datetime.strftime("%d-%m-%Y %H:%M:%S")

# Step 1: Open Run Window
p.hotkey("win", "r")
print("Open the run window")
time.sleep(3)


# Step 2: Enter a Chrome
p.write("chrome")
p.press("enter")
time.sleep(2)

# Step 3: Highlight the URL bar
p.hotkey("ctrl", "l")
p.write("https://indianexpress.com/")
p.press("enter")
time.sleep(3)

postion = p.position()
print("Current Position", postion)

# Starting position of headline
start_x = 566
start_y = 806

# Ending position of headline
end_x = 1236
end_y = 855

p.moveTo(start_x, start_y, duration=1)
p.mouseDown()
p.moveTo(end_x, end_y, duration=1)
p.mouseUp()
time.sleep(2)

p.hotkey('ctrl', 'c')
time.sleep(1)

headline = pyperclip.paste()

print("Copied Headline")
print(headline)

comment = "Important News Update"

# Open Excel
p.hotkey("win", 'r')
time.sleep(2)

p.write("excel")
p.press("enter")
time.sleep(10)

p.click(250, 180)

# p.hotkey('ctrl', 'n')
# time.sleep(8)

p.write("Date Time")
time.sleep(2)
p.press('tab')

p.write("News Heading")
time.sleep(2)
p.press("tab")

p.write("Comment")
time.sleep(2)
p.press("enter")


# Enter Data
pyperclip.copy(date_time_text)
p.hotkey('ctrl', 'v')
time.sleep(1)
p.press("tab")

pyperclip.copy(headline)
p.hotkey('ctrl', 'v')
time.sleep(1)
p.press("tab")

pyperclip.copy(comment)
p.hotkey('ctrl', 'v')
time.sleep(1)

print("Excel Data Entered Successfully")


# File details
today = datetime.now().strftime("%Y-%m-%d")
file_name = f"daily_report_{today}.xlsx"

folder_path = r"D:\SE Assignment - Gen AI\Week_1\Day_3"

# Open Save As
p.press('f12')
time.sleep(5)

# Select File Name field
p.hotkey('alt', 'n')
time.sleep(1)

# Enter complete path
full_path = os.path.join(folder_path, file_name)

p.write(full_path, interval=0.03)

time.sleep(2)

# Save
p.press('enter')
time.sleep(5)

p.press("alt", "f4")

# Verify
if os.path.isfile(full_path):
    print("SUCCESS: Excel file saved!")
    print(full_path)
else:
    print("Save not verified. Check the Excel window.")






