#Импорт модуля time для работы с задержками
import time
# Импорт необходимых модулей Selenium для работы с Chrome
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
# Импорт webdriver-manager для автоматической установки драйвера Chrome последней версии
from webdriver_manager.chrome import ChromeDriverManager


CONFIG = {
    'base_url': 'https://www.saucedemo.com/',
    'expected_inventory_url': 'https://www.saucedemo.com/inventory.html',
    'window_size': (1920, 1080),
    'credentials': {
        'standard_user': {'login': 'standard_user', 'password': 'secret_sauce'}
    }
}


LOCATORS = {
    'login_page': {
        'username': (By.ID, 'user-name'),
        'password': (By.ID, 'password'),
        'login_button': (By.ID, 'login-button'),
    },
    'products_page': {
        'title': (By.CLASS_NAME, 'title')
    }
}


def get_options(): # Опции драйвера с отключенными разрешениями и уведомлениями
    options = webdriver.ChromeOptions()
    #Не открывать браузер (режим headless)
    options.add_argument("--headless")
    return options


def open_browser(driver): #Открытие сайта указанным браузером
    # Переход на указанную страницу в браузере
    driver.get(CONFIG.get('base_url'))
    # Установка размера окна браузера в разрешение 1920x1080 (FHD)
    driver.set_window_size(*CONFIG.get('window_size'))
    print("Сайт открыт")


def close_browser(driver): #Закрытие сайта указанным браузером
    #Закрытие сайта
    driver.quit()


def fill_in_the_fields(driver, locator, field_value):
    # Получение ссылки на элемент (поле) ввода по его локатору
    user_name = driver.find_element(*locator)
    # Установка значения в поле
    user_name.send_keys(field_value)
    # Вывод сообщения в консоль
    print(f"Поле \"{user_name.get_attribute('value')}\" заполнено")
    time.sleep(1) # Задержка перед выполнением следующей команды



def click_login_button(driver, locator): # Нажатие кнопки Login
    # получение ссылки на кнопку авторизации Login
    login_button = driver.find_element(*locator)
    # Получение имени поля
    button_text = login_button.get_attribute('value')
    login_button.click() # Нажатие на кнопку
    # Вывод сообщения в консоль
    print(f"Кнопка \"{button_text}\" нажата")
    time.sleep(1) # Задержка перед выполнением следующей команды


def check_url(driver, expected_url):
    # Проверка совпадения текущего адреса страницы с адресом страницы списка товаров
    if  driver.current_url == expected_url:
        # Вывод сообщения в консоль
        print("Тест на совпадение адреса страницы с ожидаемым пройден!")
        # Задержка перед выполнением следующей команды
        time.sleep(1)
    else:
        print(f"Ожидался URL: {expected_url}, получен: {driver.current_url}")


def check_element_text(driver, locator, expected_text):
    # Проверка что страница загружена
    actual_text = driver.find_element(*locator).text

    if actual_text == expected_text:
        # Вывод сообщения в консоль
        print("Тест на загрузку страницы пройден!")
        # Задержка перед выполнением следующей команды
        time.sleep(1)
    else:
        # Вывод сообщения в консоль
        print(f"Ожидался текст: '{expected_text}', получен: '{actual_text}'")


def main(): # Основная программа
    # Получение web драйвера браузера Chrome
    driver = webdriver.Chrome(
        options=get_options(),
        service=ChromeService(ChromeDriverManager().install())
    )
    open_browser(driver) # Открытие сайта

    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['username'],
        CONFIG.get('credentials')['standard_user']['login']
    )
    # Заполнение поля пароля
    fill_in_the_fields(
        driver,
        LOCATORS.get('login_page')['password'],
        CONFIG.get('credentials')['standard_user']['password']
    )
    # Нажатие на кнопку Login
    click_login_button(
        driver,
        LOCATORS.get('login_page')['login_button']
    )

    # Проверка корректности перехода на страницу
    check_url(driver, CONFIG['expected_inventory_url'])
    check_element_text(driver, LOCATORS['products_page']['title'], 'Products')

    close_browser(driver) # Закрытие браузера


if __name__ == '__main__':
    main()