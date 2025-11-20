import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

load_dotenv()

EMAIL = os.getenv("WEBMOBI_EMAIL")
PASSWORD = os.getenv("WEBMOBI_PASSWORD")

def create_driver():
    options = Options()
    options.add_argument("--headless=new")  # headless for CI
    return webdriver.Chrome(options=options)

def login(driver):
    driver.get("https://events.webmobi.com/login")

    time.sleep(3)
    driver.find_element(By.NAME, "email").send_keys(EMAIL)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)

    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    time.sleep(5)

def create_event(driver):
    driver.get("https://events.webmobi.com/events")

    time.sleep(4)
    driver.find_element(By.XPATH, "//button[contains(text(),'Create Event')]").click()

    time.sleep(3)
    event_name = "QA-Auto-Event"
    driver.find_element(By.NAME, "eventName").send_keys(event_name)

    driver.find_element(By.XPATH, "//button[contains(text(),'Save')]").click()
    time.sleep(5)

    return event_name

def validate_event(driver, event_name):
    driver.get("https://events.webmobi.com/events")
    time.sleep(5)

    events = driver.find_elements(By.CLASS_NAME, "event-name")

    names = [e.text for e in events]
    print("EVENTS FOUND:", names)

    return event_name in names

if __name__ == "__main__":
    driver = create_driver()

    print("Logging in...")
    login(driver)

    print("Creating event...")
    name = create_event(driver)

    print("Validating event...")
    if validate_event(driver, name):
        print("SUCCESS: Event created correctly!")
    else:
        print("FAILED: Event not found!")

    driver.quit()
