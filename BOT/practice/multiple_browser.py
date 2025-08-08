from selenium import webdriver

count=int(input("enter the value how many browsers do want to open?  "))


for i in range(count):
    driver= webdriver.Chrome()
    driver.get("https://www.google.com")
    

