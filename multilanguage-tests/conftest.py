import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def pytest_addoption(parser):
    parser.addoption(
        "--language", 
        action="store", 
        default="en", 
        help="Choose language for browser: en, es, fr, de, etc."
    )

@pytest.fixture(scope="function")
def browser(request):
    language = request.config.getoption("language")
    
    # Создаем опции для Chrome
    chrome_options = Options()
    chrome_options.add_experimental_option('prefs', {
        'intl.accept_languages': language,
        'profile.default_content_setting_values.notifications': 2
    })
    
    # Устанавливаем язык через аргументы командной строки
    chrome_options.add_argument(f'--lang={language}')
    
    # Запускаем браузер
    browser = webdriver.Chrome(options=chrome_options)
    browser.implicitly_wait(5)
    
    yield browser
    browser.quit()