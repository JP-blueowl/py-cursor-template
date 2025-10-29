# Mouse Jiggler Program
# Keeps your computer awake by moving the mouse

import pyautogui
import time

def jiggle_mouse():
    """Jiggles the mouse to keep the computer awake"""
    print("Mouse jiggler started! Press Ctrl+C to stop.")
    print("The mouse will move 100 pixels every 5 seconds.")
    
    try:
        while True:
            # Move mouse 100 pixels to the right and back
            pyautogui.moveRel(100, 0, duration=0.1)  # Move right 100 pixels
            pyautogui.moveRel(-100, 0, duration=0.1)  # Move back left 100 pixels
            
            # Wait 30 seconds before next jiggle
            time.sleep(30)
            
    except KeyboardInterrupt:
        print("\nMouse jiggler stopped!")

# Run the program
if __name__ == "__main__":
    jiggle_mouse()
