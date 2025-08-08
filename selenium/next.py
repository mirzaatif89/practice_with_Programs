from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get("https://myaolcc.ca/studentportal/login/") #Here add your URL
# time.sleep(5)
try:
    Username= driver.find_element(By.ID,  "emailForm") # Here add you email
    Password= driver.find_element(By.ID, "pwdform") #password
    Username.send_keys("Zenat.azkmal@my-aolcc.com")
    Password.send_keys("Herat.786")
    driver.execute_script("window.scrollBy(0, 1000)")
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    button=driver.find_element(By.XPATH, "//button[text()='btn btn-block w-100 btn-success btnlogin']")
    button.click()
    print("Login Successful")
except:
    print("Userdata Not found")
time.sleep(33)
driver.quit()
