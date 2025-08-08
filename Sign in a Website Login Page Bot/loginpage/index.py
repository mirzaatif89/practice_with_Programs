from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://edu.tahacollege.ca/login/index.php")    


username = driver.find_element(By.ID, "username")
username.click()
username.send_keys("10697fy")
password = driver.find_element(By.ID,"password")
password.click()
password.send_keys("Taha@10697") # Replace with your actual username
LoginButton = driver.find_element(By.ID, "loginbtn")
LoginButton.click()
time.sleep(5)  # Wait for the page to load
