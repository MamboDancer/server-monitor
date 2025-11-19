import time
from math import ceil

from PIL import Image

from library.lcd.lcd_comm_rev_a import LcdCommRevA, Orientation
from utils.constants import BGSECONDCOLOR, TRANSPARENT
from utils.sysdata import SysData

WIDTH = 480
HEIGHT = 320

lcd = LcdCommRevA()
lcd.InitializeComm()
lcd.SetOrientation(Orientation.LANDSCAPE)
lcd.SetBrightness(100)

# Init layout
# Clear Display
# lcd.DisplayText(" ", 0, 0, WIDTH, HEIGHT, background_color=BGCOLOR)
lcd.DisplayBitmap("bg.jpg",0, 0, WIDTH, HEIGHT)

# Header
lcd.DisplayText("SERVER STATS", int(WIDTH / 4), 5, WIDTH, 45, font_size=32, font_color=(255,255,255), background_color=TRANSPARENT)
lcd.DisplayText(" ", 20, 50, WIDTH - 40, 5, background_color=BGSECONDCOLOR) # Line under color

lcd.DisplayText("CPU LOAD", 50, 55, font_size=24, font_color=(255,255,255), background_color=TRANSPARENT)
lcd.DisplayText("CPU TEMP", WIDTH - 175, 55, font_size=24, font_color=(255,255,255), background_color=TRANSPARENT)

lcd.DisplayText(" ", 20, 140, WIDTH - 40, 5, background_color=BGSECONDCOLOR) # Line under cpu

lcd.DisplayText("RAM LOAD", 50, 145, font_size=24, font_color=(255,255,255), background_color=TRANSPARENT)

lcd.DisplayText("RAM FREE", 50, 220, font_size=24, font_color=(255,255,255), background_color=TRANSPARENT)

lcd.DisplayText("DISK LOAD", WIDTH - 175, 145, font_size=24, font_color=(255,255,255), background_color=TRANSPARENT)
while True:
    data = SysData()
    data.get_system_info()

    # CPU LOAD
    lcd.DisplayText(str(ceil(data.get_cpu_avg_load()))+"% ", 60, 80, font_size=48, font_color=(255, 255, 255), background_color=TRANSPARENT)

    # CPU TEMP
    lcd.DisplayText(str(ceil(data.get_cpu_avg_temp()))+"C ", WIDTH - 165, 80, font_size=48, font_color=(255, 255, 255), background_color=TRANSPARENT)

    # RAM LOAD
    lcd.DisplayText(str(ceil(data.get_ram_usage())) + "% ", 60, 165, font_size=48, font_color=(255, 255, 255), background_color=TRANSPARENT)

    # RAM FREE
    lcd.DisplayText(str("{:.1f}".format(data.get_ram_free())) + "GB ", 30, 245, font_size=48, font_color=(255, 255, 255),
                    background_color=TRANSPARENT)

    # DISKS LOAD
    for i, disk in enumerate(data.info["disks"]):
        lcd.DisplayText(str(disk['mountpoint'][:1]), WIDTH - 180, 140 + ((i + 1) * 30), font_size=24, font_color=(255, 255, 255), background_color=TRANSPARENT)
        lcd.DisplayProgressBar(WIDTH - 150, 155 + ((i + 1) * 30), 100, 5, 0, 100, (ceil(disk['percent_used'])), bar_color=BGSECONDCOLOR)
    time.sleep(0.5)

