# 04 - Interactions

# 01 Create a program that jiggles the mouse so that the computer doesn't go to sleep
""" 
    Make a program that:
        1. Jiggles the mouse so that the computer doesn't go to sleep
"""

import pyautogui
import time

def jiggle_mouse():
    """Jiggles the mouse to keep the computer awake"""
    print("Mouse jiggler started! Press Ctrl+C to stop.")
    
    try:
        while True:
            # Get current mouse position
            current_x, current_y = pyautogui.position()
            
            # Move mouse 100 pixels and back
            pyautogui.moveRel(100, 0, duration=0.1)  # Move right 100 pixels
            pyautogui.moveRel(-100, 0, duration=0.1)  # Move back left 100 pixels
            
            # Wait 5 seconds before next jiggle
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\nMouse jiggler stopped!")

# Run the program
if __name__ == "__main__":
    jiggle_mouse()


# 02 Create a python program that asks the user for a URL and downloads the corresponding video in the lowest quality. Use a reliable library and no APIs.
""" 
    Make a program that:
        1. Asks the user for a URL
        2. Downloads the corresponding video in the lowest quality
"""


# 03 Automate your browser to answer this survey: https://forms.gle/uXPeoEpXkdFEfRw49
""" 
    Make a program that:
        1. Opens the browser
        2. Navigates to the survey URL
        3. Answers the survey
"""


# 04 Automate your browser to scrape this jobs page: https://people.bamboohr.com/careers
""" 
    Make a program that:
        1. Opens the browser
        2. Navigates to the jobs page URL
        3. Scrapes the jobs page
"""


# 05 Make a website showing the wave height in Nazare
""" 
    Make a program that:
        1. Gets the wave height in Nazare
        2. Creates a website showing the wave height
"""