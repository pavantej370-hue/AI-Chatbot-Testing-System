from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://chat.openai.com")

time.sleep(10)  # login manually

input_box = driver.find_element(By.TAG_NAME, "textarea")
input_box.send_keys("What is AI?")
input_box.submit()

time.sleep(10)

responses = driver.find_elements(By.CSS_SELECTOR, ".markdown")
print(responses[-1].text)

driver.quit()
