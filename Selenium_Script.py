from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def run_selenium_form_demo():
    # Initialize the Chrome driver (Selenium Manager handles the binary download automatically)
    browser = webdriver.Chrome()

    try:
        print("Navigating to demo site...")
        #Used https://practicetestautomation.com/practice-test-login/ as the demo site
        browser.get("https://practicetestautomation.com/practice-test-login/")
        browser.implicitly_wait(5)  #Delays it so that it doesn't execute the code beneath this is to ensure it doesn't sends an error as a result of the page not fully loading. 
        print("Filling out the form...")
        # 2. Find elements by ID and fill the form
        browser.find_element(By.ID, "username").send_keys("student")
        browser.find_element(By.ID, "password").send_keys("Password123")

        browser.find_element(By.ID, "submit").click()

        print("Waiting for and asserting success message...")
        
        wait = WebDriverWait(browser, 5) 
        success_heading = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "post-title"))
        )
        
        # The assertion: if this is false, the script throws an AssertionError
        assert "Logged In Successfully" in success_heading.text, "Assertion Failed: Success message not found!"

        print("✅ Automation complete: Form filled and success message asserted.")

    finally:
        # Close the browser even if the script fails
        browser.quit()

if __name__ == "__main__":
    run_selenium_form_demo()
