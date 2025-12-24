import pytest
from selenium import webdriver

from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.firefox_profile import FirefoxProfile

def pytest_addoption(parser):
    parser.addoption('--language', action='store', default=None,
                     help="Choose language")
    parser.addoption('--browser_name', action='store', default='Chrome',
                     help='Choose browser: Chrome, Firefox')


@pytest.fixture(scope='function')
def browser(request):
    #Сначала получаем язык
    language = request.config.getoption("language", default='en')
    if not language:
        raise pytest.UsageError("--language should be set")

    #Получаем инфу какой браузер. Если параметр браузера не задан (в данном случае все что не фаерфокс), то по умолчанию будет хром.
    browser_name = request.config.getoption('browser_name')
    if browser_name == 'firefox':
        print('\nstart firefox browser for test..')
        options = FirefoxOptions()
        firefox_profile = FirefoxProfile()
        firefox_profile.set_preference("intl.accept_languages", language)
        firefox_profile.set_preference("javascript.enabled", False)
        options.profile = firefox_profile
        browser = webdriver.Firefox(options=options)


    else:
        print('\nstart chrome browser for test..')
        options = ChromeOptions()
        options.add_experimental_option('prefs', {'intl.accept_languages': language})
        browser = webdriver.Chrome(options=options)

    yield browser
    print('\nquit browser..')
    browser.quit()
