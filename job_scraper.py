# Job Scraper Program
# Automates browser to scrape jobs from BambooHR careers page

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

def scrape_jobs():
    """Opens browser, navigates to jobs page, and scrapes job information"""
    print("Starting job scraper...")
    
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    try:
        # Open browser
        print("Opening browser...")
        driver = webdriver.Chrome(options=chrome_options)
        
        # Navigate to jobs page
        print("Navigating to jobs page...")
        driver.get("https://people.bamboohr.com/careers")
        
        # Wait for page to load
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        
        # Get page title
        page_title = driver.title
        print(f"Page title: {page_title}")
        
        # Look for job listings (common selectors)
        job_elements = driver.find_elements(By.CSS_SELECTOR, "[class*='job'], [class*='position'], [class*='career']")
        
        if job_elements:
            print(f"Found {len(job_elements)} potential job elements")
            for i, job in enumerate(job_elements[:5]):  # Show first 5
                try:
                    text = job.text.strip()
                    if text:
                        print(f"Job {i+1}: {text[:100]}...")
                except:
                    pass
        else:
            print("No job elements found with common selectors")
            # Try to get all text content
            page_text = driver.find_element(By.TAG_NAME, "body").text
            print(f"Page contains {len(page_text)} characters of text")
        
        # Save page source
        with open("jobs_page.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        print("Page source saved to jobs_page.html")
        
    except Exception as e:
        print(f"Error occurred: {e}")
    
    finally:
        # Close browser
        print("Closing browser...")
        driver.quit()
        print("Job scraping completed!")

# Run the program
if __name__ == "__main__":
    scrape_jobs()
