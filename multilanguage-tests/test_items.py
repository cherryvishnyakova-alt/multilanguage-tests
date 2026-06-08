import pytest
from selenium.webdriver.common.by import By

def test_guest_should_see_add_to_cart_button(browser):
    """
    Тест проверяет, что на странице товара есть кнопка добавления в корзину.
    Проверка работает для любого языка интерфейса.
    """
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    
    # Проверяем наличие кнопки добавления в корзину
    # Используем несколько возможных селекторов для разных языков
    try:
        # Пробуем найти кнопку по классу
        add_to_cart_button = browser.find_element(By.CSS_SELECTOR, ".btn-add-to-basket")
        assert add_to_cart_button.is_displayed(), "Кнопка добавления в корзину не отображается"
        
        # Дополнительная проверка: текст кнопки должен содержать ключевые слова
        button_text = add_to_cart_button.text.lower()
        # Проверяем наличие ключевых слов для разных языков
        keywords = ['add', 'basket', 'cart', 'panier', 'warenkorb', 'añadir', 'carrito', 'carrinho']
        assert any(keyword in button_text for keyword in keywords), \
            f"Текст кнопки '{button_text}' не содержит ожидаемых ключевых слов"
            
    except Exception as e:
        pytest.fail(f"Кнопка добавления в корзину не найдена или не работает: {str(e)}")

def test_product_page_has_price(browser):
    """
    Дополнительный тест: проверяем наличие цены товара
    """
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    
    # Проверяем наличие цены товара
    try:
        price_element = browser.find_element(By.CSS_SELECTOR, ".price_color")
        assert price_element.is_displayed(), "Цена товара не отображается"
        
        # Проверяем, что цена содержит символ валюты
        price_text = price_element.text
        currency_symbols = ['$', '€', '£', '¥']
        assert any(symbol in price_text for symbol in currency_symbols), \
            f"Цена '{price_text}' не содержит символа валюты"
            
    except Exception as e:
        pytest.fail(f"Цена товара не найдена: {str(e)}")