from selenium import webdriver
import time
driver= webdriver.Chrome()
driver.get("https://www.youtube.com")
driver.get("https://www.freepik.com")
driver.get("https://www.fiverr.com")
time.sleep(49)
driver.quit()
