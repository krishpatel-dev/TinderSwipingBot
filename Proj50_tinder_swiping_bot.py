from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import ElementClickInterceptedException, NoSuchElementException
from time import sleep

FB_EMAIL = "YOUR FACEBOOK LOGIN EMAIL"  # Your Facebook login email
FB_PASSWORD = "YOUR FACEBOOK PASSWORD"  # Your Facebook password

driver = webdriver.Chrome()  # Launch Chrome browser

driver.get("http://www.tinder.com")  # Open Tinder website

sleep(2)  # Wait for page to load
login_button = driver.find_element(By.XPATH, value='//*[text()="Log in"]')  # Find "Log in" button
login_button.click()  # Click login button

sleep(2)  # Wait for login modal
fb_login = driver.find_element(By.XPATH, value='//*[@id="modal-manager"]/div/div/div[1]/div/div[3]/span/div[2]/button')  # Find "Login with Facebook" button
fb_login.click()  # Click Facebook login

sleep(2)  # Wait for new window
base_window = driver.window_handles[0]  # Main Tinder window
fb_login_window = driver.window_handles[1]  # Facebook login popup
driver.switch_to.window(fb_login_window)  # Switch to Facebook login window
print(driver.title)  # Print current window title

email = driver.find_element(By.XPATH, value='//*[@id="email"]')  # Find email input
password = driver.find_element(By.XPATH, value='//*[@id="pass"]')  # Find password input
email.send_keys(FB_EMAIL)  # Enter email
password.send_keys(FB_PASSWORD)  # Enter password
password.send_keys(Keys.ENTER)  # Press Enter to login

driver.switch_to.window(base_window)  # Switch back to Tinder window
print(driver.title)  # Print Tinder window title

sleep(5)  # Wait for Tinder to load

allow_location_button = driver.find_element(By.XPATH, value='//*[@id="modal-manager"]/div/div/div/div/div[3]/button[1]')  # Find "Allow Location" button
allow_location_button.click()  # Click allow location

notifications_button = driver.find_element(By.XPATH, value='//*[@id="modal-manager"]/div/div/div/div/div[3]/button[2]')  # Find "Enable Notifications" button
notifications_button.click()  # Click to dismiss notifications

cookies = driver.find_element(By.XPATH, value='//*[@id="content"]/div/div[2]/div/div/div[1]/button')  # Find "Accept Cookies" button
cookies.click()  # Accept cookies

# Tinder free accounts have 100 likes per day
for n in range(100):
    sleep(1)  # Small delay between likes
    try:
        print("called")  # Debug message
        like_button = driver.find_element(By.XPATH, value=
            '//*[@id="content"]/div/div[1]/div/main/div[1]/div/div/div[1]/div/div[2]/div[4]/button')  # Find "Like" button
        like_button.click()  # Click Like button

    except ElementClickInterceptedException:  # Handle if a popup blocks the Like button
        try:
            match_popup = driver.find_element(By.CSS_SELECTOR, value=".itsAMatch a")  # Find "It's a Match" popup
            match_popup.click()  # Close match popup

        except NoSuchElementException:  # If no popup, wait and retry
            sleep(2)

driver.quit()  # Close browser after finishing
