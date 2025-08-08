from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from datetime import datetime
import pandas as pd
from openpyxl import load_workbook


# ---------------------------
# Setup WebDriver and Login
# ---------------------------

def login_to_portal(driver, username, password):
    expected_url = "https://myaolcc.ca/sturttdentportal/login/"
    driver.get("https://myaolcc.ca/studentportal/login/")

    driver.get(expected_url)
    time.sleep(3)

    #-----------------------------
    #  Verify Url
    #-----------------------------
    # actual_url = driver.current_url
    # if not actual_url.startswith(expected_url):
    #  raise Exception(f"URL Mismatch! Expected: {expected_url}, Got: {actual_url}")
    

    print(f"Logging in with: {username}")
    driver.find_element(By.ID, "emailForm").send_keys(username)
    driver.find_element(By.ID, "pwdform").send_keys(password)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(2)
    driver.find_element(By.XPATH, '/html/body/div/div/div/div[2]/div/form/div[4]/button').click()
    time.sleep(10)

#-----------------------------
# match Url
#------------------------------


# ---------------------------
# Navigate to Attendance Page
# ---------------------------

def open_attendance_page(driver):
    attendance_btn = driver.find_element(By.XPATH, '//*[@id="navbar-navlist"]/li[4]/a')
    attendance_btn.click()
    time.sleep(3)


# ---------------------------
# Fetch Table Data
# ---------------------------

def extract_table_rows(driver):
    rows = driver.find_elements(By.XPATH, "//table/tbody/tr")
    data = []
    for r in rows:
        cells = r.find_elements(By.TAG_NAME, "td")
        if len(cells) == 8:
            row_data = [cell.text for cell in cells]
            data.append(row_data)
            print(row_data)
    return data


# ---------------------------
# Save Data to Excel Sheet
# ---------------------------

def save_to_excel(data, sheet_name="Sheet1"):
    df = pd.DataFrame(data, columns=['SRno', 'Month', 'Day', 'SignIn', 'Signout', 'TotalTime', 'Attendance', 'Action'])
    df.to_excel('output.xlsx', index=False)
    workbook = load_workbook("output.xlsx")
    sheet = workbook.create_sheet(title=sheet_name)
    sheet.append(df.columns.tolist())
    for row in data:
        sheet.append(row)
    workbook.save("output.xlsx")


# ---------------------------
# Select Filter Dropdowns
# ---------------------------

def apply_filters(driver, current_month, current_year):
    driver.find_element(By.XPATH, "/html/body/section[2]/div/form/div[2]/select").click()
    time.sleep(2)
    driver.find_element(By.XPATH, "/html/body/section[2]/div/form/div[2]/select/option[3]").click()  # Monthly
    time.sleep(2)

    # ----------------------------------------
    #                   Month
    #----------------------------------------
    month_select = driver.find_element(By.XPATH, '/html/body/section[2]/div/form/div[3]/select')
    month_select.click()
    time.sleep(1)
    month_select.send_keys(current_month)

    # Year
    year_select = driver.find_element(By.XPATH, '/html/body/section[2]/div/form/div[4]/select')
    year_select.click()
    time.sleep(1)
    year_select.send_keys(current_year)

    # Click search
    driver.find_element(By.XPATH, "/html/body/section[2]/div/form/div[5]/input").click()
    time.sleep(5)


# ---------------------------
# Match Date and Save
# ---------------------------

def match_date_and_save(required_date):
    xls = pd.ExcelFile('output.xlsx')
    matched_all_rows = []
    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        if 'Month' in df.columns:
            df['Month'] = df['Month'].astype(str)
            matched = df[df['Month'] == required_date]
            if not matched.empty:
                print(f" Date {required_date} found in sheet: {sheet_name}")
                print(matched)
                matched_all_rows.append(matched)

    # Append matched rows to new sheet
    workbook = load_workbook('output.xlsx')
    new_sheet = workbook.create_sheet(title="Fatch Data")
    new_sheet.append(['SRno', 'Month', 'Day', 'SignIn', 'Signout', 'TotalTime', 'Attendance', 'Action'])
    for df in matched_all_rows:
        for row in df.values.tolist():
            new_sheet.append(row)
    workbook.save('output.xlsx')


# ---------------------------
# Main Function
# ---------------------------

def attandence(username, password, required_month=None, required_date=None, current_month=None, required_year=None, current_year=None):
    driver = webdriver.Chrome()

    try:
        login_to_portal(driver, username, password)
        open_attendance_page(driver)

        print(" Initial Table Data")
        base_data = extract_table_rows(driver)
        save_to_excel(base_data, sheet_name="Initial")

        # If filters are required
        if required_month and required_year:
            if not required_date:
                raise ValueError(" Date Required For Data Filter")

            apply_filters(driver, current_month or datetime.now().strftime("%B"), current_year or str(datetime.now().year))

            print(" Filtered Table Data")
            filtered_data = extract_table_rows(driver)
            save_to_excel(filtered_data, sheet_name="Filtered")

        # Match required date
        if required_date:
            match_date_and_save(required_date)

    except Exception as e:
        print(f" Error: {e}")
    
    print(" Successfully stored and driver closed.")


# ---------------------------
# Run the Script
# ---------------------------

if __name__ == "__main__":
    usernames1 = 'Zenat.akmal@my-aolcc.com'
    passwords1 = 'Herat.786'
    attandence(
        username=usernames1,
        password=passwords1,
        required_month=True,
        required_date='2025-03-13',
        current_month="March",
        required_year=True,
        current_year="2025"
    )
