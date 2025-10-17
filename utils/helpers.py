import time
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def wait_for_element(driver, by, value, timeout=20):
    try:
        return WebDriverWait(driver, timeout).until(EC.presence_of_element_located((by, value)))
    except Exception:
        return None
    
def scroll_into_view(driver, element):
    """Scroll supaya elemen terlihat di viewport"""
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    time.sleep(1)

def screenshot_element(driver: WebDriver, element: WebElement, name: str = "Element Screenshot"):
    """
    Ambil screenshot elemen tertentu dan attach ke Allure report.
    """
    try:
        driver.execute_script("arguments[0].scrollIntoView(true);", element)
        png = element.screenshot_as_png
        allure.attach(png, name=name, attachment_type=allure.attachment_type.PNG)
    except Exception as e:
        print(f"⚠️ Gagal ambil screenshot elemen '{name}': {e}")
