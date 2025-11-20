from run import create_driver, login, create_event, validate_event

def test_full_flow():
    driver = create_driver()
    login(driver)
    event_name = create_event(driver)
    assert validate_event(driver, event_name)
    driver.quit()
