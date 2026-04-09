from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://www.google.com")

search = driver.find_element(By.NAME, "q")
search.send_keys("Python Selenium tutorial")
search.submit()

time.sleep(10)

driver.quit()