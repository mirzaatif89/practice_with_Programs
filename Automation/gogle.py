from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver= webdriver.Chrome()
driver.get("https://www.google.com")
driver.get("https://www.youtube.com/")
search_box = driver.find_element(By.NAME, "search_query")
search_box.send_keys("https://www.youtube.com/@CarryMinati")
search_box.submit()


time.sleep(333)