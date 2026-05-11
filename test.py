from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def test_1_search():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    try:
        driver.get("https://ru.wikipedia.org")
        search_box = driver.find_element(By.NAME, "search")
        search_box.send_keys("Москва")
        search_box.send_keys(Keys.RETURN)
        
        # Синхронизация с загрузкой страницы
        time.sleep(2)
        assert "Москва" in driver.title
        print("Test 1: OK - Поиск статьи выполнен")
    except Exception as e:
        print(f"Test 1: FAILED - {e}")
    finally:
        driver.quit()

def test_2_language_links():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    try:
        driver.get("https://ru.wikipedia.org/wiki/Россия")
        time.sleep(2)
        
        # Ищем все ссылки с атрибутом hreflang
        lang_links = driver.find_elements(By.CSS_SELECTOR, "a[hreflang]")
        # Фильтруем только ссылки на другие языковые разделы Википедии
        valid_links = [link for link in lang_links if "wikipedia.org" in link.get_attribute("href")]
        
        assert len(valid_links) >= 5
        print(f"Test 2: OK - Найдено {len(valid_links)} языковых ссылок")
    except Exception as e:
        print(f"Test 2: FAILED - {e}")
    finally:
        driver.quit()

def test_3_internal_navigation():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    try:
        driver.get("https://ru.wikipedia.org/wiki/Россия")
        time.sleep(2)
        
        # Поиск ссылки внутри основного контента с частичным совпадением пути
        target_link = driver.find_element(By.CSS_SELECTOR, "#mw-content-text a[href*='/wiki/Москва']")
        target_link.click()
        
        time.sleep(2)
        assert "Москва" in driver.title
        print("Test 3: OK - Переход по внутренней ссылке выполнен")
    except Exception as e:
        print(f"Test 3: FAILED - {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    test_1_search()
    test_2_language_links()
    test_3_internal_navigation()
