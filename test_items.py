import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
#Открываем ссылку

class TestOpenStorePage():
    def test_open_store_page(self, browser):
        browser.get(" http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")

        #Команда, которую надо добавить по условиям теста.
        time.sleep(10)


        # Ждем прогрузки страницы и ищем кнопку.
        wait1 = WebDriverWait(browser, 80).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'button.btn-add-to-basket'))
        )
        assert wait1

