import time
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from utils.helpers import wait_for_element, scroll_into_view, screenshot_element

def test_distro_herbal_bug(driver: WebDriver):
    driver.get("https://distroherbalindonesia.com/")
    time.sleep(2)
    bugs = []

    # -------------------
    # Homepage menu check
    # -------------------
    expected_menus = ["Home", "About Us", "Products", "Blog", "Contact Us"]
    menu_items = driver.find_elements(By.XPATH, '//ul[@id="menu-main-menu"]/li/a')
    menu_texts = [m.text.strip() for m in menu_items]
    missing_menus = [m for m in expected_menus if m not in menu_texts]
    if missing_menus:
        bugs.append(f"Homepage missing menus: {missing_menus}")
    print("✅ Homepage menus:", menu_texts)

    # -------------------
    # Shop Now button
    # -------------------
    try:
        shop_now = driver.find_element(By.XPATH, '//a[contains(@class,"elementor-button") and .//span[text()="Shop Now"]]')
        screenshot_element(driver, shop_now, "Shop Now Button Bug")
        shop_now.click()
        time.sleep(2)
        if driver.current_url.rstrip("/") == "https://distroherbalindonesia.com":
            bugs.append(
                "Shop Now Button on Homepage Does Not Navigate to Shop\n"
                "Actual: hanya me-refresh halaman\nExpected: harus ke halaman Shop / Produk"
            )
    except Exception as e:
        bugs.append(f"Shop Now button check failed: {e}")

    # -------------------
    # Footer links bug (loop)
    # -------------------
    footer_links = {
        "Disclaimer": '//*[@id="menu-item-2740"]/a',
        "Privacy Policy": '//*[@id="menu-item-2741"]/a',
        "Delivery": '//*[@id="menu-item-2734"]/a',
        "Payment": '//*[@id="menu-item-2735"]/a',
        "Purchase Returns": '//*[@id="menu-item-2736"]/a',
        "Customer Care": '//*[@id="menu-item-2737"]/a'
    }
    for name, xpath in footer_links.items():
        try:
            link = driver.find_element(By.XPATH, xpath)
            time.sleep(1)
            scroll_into_view(driver, link)
            screenshot_element(driver, link, f"Footer Link Bug: {name}")
            driver.execute_script("arguments[0].click();", link)  # klik pakai JS
            time.sleep(1)
            if driver.execute_script("return window.scrollY") < 100:
              bugs.append(
                f"Footer Links Scroll to Top Instead of Navigating to Relevant Pages\n"
                f"Link: {name}\nActual: scroll ke top\nExpected: harus navigasi ke halaman/section terkait"
            )
            # Kembali ke homepage untuk klik link berikutnya
            driver.get("https://distroherbalindonesia.com/")
            time.sleep(2)
        except Exception as e:
            bugs.append(f"Footer link '{name}' check failed: {e}")

    # -------------------
    # Pages loop
    # -------------------
    pages = [
        {"name": "About Us", "xpath": '//li[@id="menu-item-3529"]/a', "check_lorem": True},
        {"name": "Products", "xpath": '//li[@id="menu-item-4808"]/a', "check_product": 'Propolis Melia'},
        {"name": "Blog", "xpath": '//li[@id="menu-item-3533"]/a', "check_lorem": True},
        {"name": "Contact Us", "xpath": '//li[@id="menu-item-3552"]/a', "check_contact_lorem": True},
    ]

    for page in pages:
        try:
            link = driver.find_element(By.XPATH, page["xpath"])
            driver.execute_script("arguments[0].click();", link)
            time.sleep(2)
            # About Us or Blog Lorem Ipsum
            if page.get("check_lorem"):
                lorem_paragraphs = driver.find_elements(By.XPATH, '//p[contains(text(),"Lorem ipsum")]')
                if lorem_paragraphs:
                    scroll_into_view(driver, lorem_paragraphs[0])
                    screenshot_element(driver, lorem_paragraphs[0], f"{page['name']} Lorem Ipsum")
                    bugs.append(f"{page['name']} menampilkan Lorem Ipsum: {[p.text for p in lorem_paragraphs]}")
            # Products
            if page.get("check_product"):
                product_elem = wait_for_element(driver, By.XPATH, f'//div[@class="eishop-list-item"]//span[contains(text(),"{page["check_product"]}")]')
                if product_elem:
                    scroll_into_view(driver, product_elem)
                    screenshot_element(driver, product_elem, f"Produk {page['check_product']}")
                else:
                    bugs.append(f"Produk '{page['check_product']}' tidak ditemukan di halaman {page['name']}")
            # Contact Us Lorem Ipsum
            if page.get("check_contact_lorem"):
                lorem_elem = driver.find_elements(By.XPATH, '//p[contains(text(),"Lorem ipsum dolor sit amet")]')
                if lorem_elem:
                    scroll_into_view(driver, lorem_elem[0])
                    screenshot_element(driver, lorem_elem[0], "Contact Us Lorem Ipsum")
                    bugs.append(
                        "Contact Us Section Displays Placeholder Text\n"
                        "Actual: Lorem Ipsum masih terdapat di atas form fields\nExpected: harus menampilkan deskripsi resmi"
                    )
        except Exception as e:
            bugs.append(f"{page['name']} verification failed: {e}")

    # -------------------
    # Raise assertion if any bug found
    # -------------------
    if bugs:
        raise AssertionError("🚨 Bug ditemukan:\n" + "\n".join(bugs))
