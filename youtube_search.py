from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

# Open Browser
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Navigate to YouTube
driver.get("https://www.youtube.com")

# Wait for page to load
time.sleep(2)

# Maximize window
driver.maximize_window()

# Locate search box and enter text
search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("open source software")

# Press Enter to search
search_box.send_keys(Keys.RETURN)

# Wait to view results
time.sleep(5)

print("YouTube Search Automation Completed Successfully!")

# Close browser
driver.quit()