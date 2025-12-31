from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as ec
import os
from datetime import timedelta,date
from time import sleep
from selenium.webdriver.support.wait import WebDriverWait
driver_options = webdriver.ChromeOptions()
driver_options.add_experimental_option("detach", True)
user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
driver_options.add_argument(f"--user-data-dir={user_data_dir}")
driver = webdriver.Chrome(options=driver_options)
wait=WebDriverWait(driver,3)

def retry(func, retries=7, description=None):
    for i in range(retries):
        try:
            print(f"Trying {description}. Attempt: {i + 1}")
            return func()
        except (TimeoutException,NoSuchElementException)as e:
            print(f"Error in {description}:{e}")
            if i == retries - 1:
                print(f"Failed {description} after {retries} attempts.")
                raise
            sleep(2)
def login():
    ACCOUNT_EMAIL = "jeevarathinam@test.com"
    ACCOUNT_PASSWORD = "jeeva@1930"
    GYM_URL = "https://appbrewery.github.io/gym/"
    driver.get(GYM_URL)
    log = wait.until(ec.element_to_be_clickable((By.XPATH,'//*[@id="login-button"]')))
    log.click()
    mail = wait.until(ec.presence_of_element_located((By.XPATH, '//*[@id="email-input"]')))
    mail.send_keys(ACCOUNT_EMAIL)
    password = wait.until(ec.presence_of_element_located((By.XPATH,'//*[@id="password-input"]')))
    password.send_keys(ACCOUNT_PASSWORD, Keys.ENTER)
    wait.until(ec.presence_of_element_located((By.ID,"schedule-page")))

def book_class():
    target=[]
    tue_day = 1
    thurs_day = 3
    current_date = date.today()
    for i in range(0,7):
        if current_date.weekday() == tue_day:
            target_1=current_date
            target.append(target_1)
        elif current_date.weekday()==thurs_day:
            target_2=current_date
            target.append(target_2)
        current_date+=timedelta(1)

    for i in range(0,2):
        try:
            sleep(2)
            book=wait.until(ec.presence_of_element_located((By.ID,f"book-button-spin-{target[i]}-1800")))
            driver.execute_script("arguments[0].scrollIntoView();", book)
            sleep(1)
            state=book.text
            if state=="Booked":
                print(f"✓ Already booked: Spin Class on  {target[i]}")
            elif state=="Join Waitlist":
                book.click()
                print(f"✓ Joined waitlist for: Spin Class on  {target[i]}")
            elif state=="Waitlisted":
                print(f"✓ Already on waitlist: Spin Class on  {target[i]}")
            else:
                book.click()
                print(f"✓ Booked: Spin Class on  {target[i]}")
        except TimeoutException:
            print("Sorry there is no class for the given date.")

def mybooking():
    mybooking=wait.until(ec.presence_of_element_located((By.XPATH,'//*[@id="my-bookings-link"]')))
    mybooking.click()
    bookedpluswaitlised=driver.find_elements(by=By.CLASS_NAME,value="MyBookings_bookingCard__VRdrR")
    total=len(bookedpluswaitlised)
    waitlisted=driver.find_elements(by=By.CLASS_NAME,value="MyBookings_waitlist__rD_tl")
    waited=len(waitlisted)
    booked=total-waited
    print("--- BOOKING SUMMARY ---")
    print(f"Classes booked:{booked}")
    print(f"Waitlists joined:{waited}")
    print(f"Total number of events:{total}")
    driver.close()
retry(login, description="login")
retry(book_class, description="booking")
retry(mybooking, description="mybooking")

