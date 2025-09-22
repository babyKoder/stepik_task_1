import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as Ec
from selenium.webdriver.support.ui import WebDriverWait

LINK = 'http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/'
TIMEOUT = 5
BTN_ADD_TO_BASKET_LOCATOR = (By.XPATH, '//*[contains(@class,"btn-add-to-basket")]')
SUCCESS_ALERT_MGS_LOCATOR = (By.XPATH, '//*[contains(@class,"alert-success")]')

def test_button_add_to_basket(browser):
    browser.get(LINK)
    wait = WebDriverWait(browser, TIMEOUT)

    btn_add_to_basket = wait.until(Ec.element_to_be_clickable(BTN_ADD_TO_BASKET_LOCATOR))
    btn_add_to_basket.click()
    success_alert_message = wait.until(Ec.visibility_of_all_elements_located(SUCCESS_ALERT_MGS_LOCATOR))

    expected_result = 2
    actual_result = len(success_alert_message)

    assert actual_result == expected_result, f'error count success alert message = {actual_result}'
    time.sleep(2)
