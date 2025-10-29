# Survey Automation Program
# Automates browser to answer a survey

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys

def answer_survey():
    """Opens browser, navigates to survey, and answers it"""
    print("Starting survey automation...")
    
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    # Remove headless mode so you can see what's happening
    
    try:
        # Open browser
        print("Opening browser...")
        driver = webdriver.Chrome(options=chrome_options)
        
        # Navigate to survey
        print("Navigating to survey...")
        driver.get("https://forms.gle/uXPeoEpXkdFEfRw49")
        
        # Wait for page to load
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        print("Survey page loaded!")
        print("You can now manually fill out the survey or let the program try to find form elements...")
        
        # Fill in the form fields
        try:
            print("Filling in the form...")
            
            # Wait for form to load
            time.sleep(3)
            
            # Fill Name field (first text input)
            try:
                # Get all text inputs and use the first one for name
                text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
                if text_inputs:
                    name_field = text_inputs[0]  # First text input is name
                    name_field.clear()
                    name_field.send_keys("J.P. - tentativa 4")
                    print("Name filled: J.P. - tentativa 4")
                else:
                    print("Could not find name field")
            except Exception as e:
                print(f"Error with name field: {e}")
            
            # Fill Email field (second text input or specific email selector)
            try:
                # Try email-specific selectors first
                email_selectors = [
                    "input[type='email']",
                    "div[jsmodel='CP1oW'] input",
                    "div[data-params*='Email'] input"
                ]
                
                email_field = None
                for selector in email_selectors:
                    try:
                        email_field = driver.find_element(By.CSS_SELECTOR, selector)
                        break
                    except:
                        continue
                
                # If no specific email field found, try second text input
                if not email_field:
                    text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
                    if len(text_inputs) > 1:
                        email_field = text_inputs[1]  # Second text input is email
                
                if email_field:
                    email_field.clear()
                    email_field.send_keys("J.P.@urock.come")
                    print("Email filled: J.P.@urock.come")
                else:
                    print("Could not find email field with any selector")
            except Exception as e:
                print(f"Error with email field: {e}")
            
            # Fill Address field (try different selectors)
            try:
                address_field = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='address'], input[placeholder*='Address'], textarea")
                address_field.clear()
                address_field.send_keys("Rua sobe e desce")
                print("Address filled: Rua sobe e desce")
            except:
                print("Could not find address field")
            
            # Fill Phone field (try multiple selectors)
            try:
                # Try different selectors for phone field
                phone_selectors = [
                    "input[type='tel']",
                    "input[placeholder*='phone']",
                    "input[placeholder*='Phone']",
                    "input[name*='phone']",
                    "input[id*='phone']",
                    "input[placeholder*='telefone']",
                    "input[placeholder*='Telefone']"
                ]
                
                phone_field = None
                for selector in phone_selectors:
                    try:
                        phone_field = driver.find_element(By.CSS_SELECTOR, selector)
                        break
                    except:
                        continue
                
                if phone_field:
                    phone_field.clear()
                    phone_field.send_keys("112")
                    print("Phone filled: 112")
                else:
                    print("Could not find phone field with any selector")
            except Exception as e:
                print(f"Error with phone field: {e}")
            
            # Fill Comments field
            try:
                comments_field = driver.find_element(By.CSS_SELECTOR, "textarea")
                comments_field.clear()
                comments_field.send_keys("No comment")
                print("Comments filled: No comment")
            except:
                print("Could not find comments field")
            
            print("Form filling completed!")
            
            # Wait to see the filled form
            print("Waiting 5 seconds to see the filled form...")
            time.sleep(5)
            
        except Exception as e:
            print(f"Error filling form: {e}")
        
        # Submit the form
        try:
            print("Looking for submit button...")
            
            # Try multiple selectors for submit button
            submit_selectors = [
                "button[type='submit']",
                "input[type='submit']",
                "button",
                "div[role='button']",
                "span[role='button']",
                "button[jsname]",
                "div[jsname]",
                "span[jsname]"
            ]
            
            submit_button = None
            for selector in submit_selectors:
                try:
                    submit_button = driver.find_element(By.CSS_SELECTOR, selector)
                    print(f"Found submit button with selector: {selector}")
                    print(f"Button text: {submit_button.text}")
                    break
                except:
                    continue
            
            if submit_button:
                # Scroll to button to make sure it's visible
                driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
                time.sleep(1)
                
                # Click the submit button
                print("Clicking submit button...")
                submit_button.click()
                print("Form submitted successfully!")
                
                # Wait a moment to see the result
                time.sleep(5)
            else:
                print("Could not find submit button with any selector")
                
        except Exception as e:
            print(f"Error clicking submit button: {e}")
            print("You may need to submit the form manually.")
        
        print("Survey automation completed!")
        print("Note: This program shows you the form elements found.")
        print("For actual form filling, you would need to customize the selectors for this specific survey.")
        
    except Exception as e:
        print(f"Error occurred: {e}")
    
    finally:
        # Close browser
        print("Closing browser...")
        driver.quit()
        print("Survey automation completed!")

# Run the program
if __name__ == "__main__":
    answer_survey()
