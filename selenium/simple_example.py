from selenium import webdriver
import time

driver=webdriver.Chrome()

driver.get("https://chatgpt.com/?utm_source=google&utm_medium=paidsearch_brand&utm_campaign=DEPT_SEM_Google_Brand_Acquisition_APAC_Pakistan_Consumer_CPA_BAU_Mix_OfficialEnglish_HighRisk&utm_term=chatgpt&gad_source=1&gad_campaignid=22264922047&gbraid=0AAAAA-IW-UVz9p_1nFeQVQKj83zFEXi0i&gclid=CjwKCAjwz_bABhAGEiwAm-P8YVo8dFsfe20u8iwAZtBaYPkQwpvJY5tJZqeUJDs1DuVaIaFUpzax-xoCAkcQAvD_BwE")

time.sleep(50)
driver.quit()