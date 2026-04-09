from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

# Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.google.com")

element = driver.find_element(By.NAME, "q")

element.click()              # Click
element.send_keys("Hello")   # Type

# Read the entered value or visible text
element_value = element.get_attribute("value")
print(element_value)

driver.back()                # Go back
driver.refresh()             # Refresh

driver.quit()