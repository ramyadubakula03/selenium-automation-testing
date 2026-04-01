from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

# ❌ Enter invalid credentials
driver.find_element(By.ID, "username").send_keys("wronguser")
driver.find_element(By.ID, "password").send_keys("wrongpassword")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

try:
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "flash"))
    )
    
    # ❌ Check for error message
    if "Your username is invalid!" in driver.page_source:
        print("Invalid Login Test Passed ✅")
    else:
        print("Invalid Login Test Failed ❌")

except:
    print("Invalid Login Test Failed ❌")

driver.quit()