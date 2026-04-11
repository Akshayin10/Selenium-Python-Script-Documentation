import time #to control time
from selenium import webdriver #interact with browswer
from selenium.webdriver.common.by import By #HTML elements
from selenium.webdriver.support.ui import WebDriverWait #control specific task
from selenium.webdriver.support import expected_conditions as EC #easily access the driver

#lanuch a browser
driver = webdriver.Chrome() #give any browser

#add and control element
driver.get("https://www.google.com/?zx=1775797681586") 
driver.maximize_window() #Window maximize
time.sleep(2) #time 2s given

#Interacting with the signup button
signup_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH,'//*[@id="gb"]/div[3]/a'))) #inspect-->ctrl+shift+C-->click signin button-->select the signin code in the inpectarea-->right click-->copy--> XPATH
signup_button.click()
print("Signed in")