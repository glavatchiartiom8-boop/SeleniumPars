import time
import csv
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
url = "https://www.divan.ru/cheboksary/category/tovary-dlya-zhivotnyh?sort=0"
driver.get(url)

wait = WebDriverWait(driver, 20)

goods_for_animals = driver.find_elements(By.CSS_SELECTOR, 'div.ProductCardMain_card__KQzzn')
parsed_data = []
print("Найдено товаров:", len(goods_for_animals))
for goods in goods_for_animals:
    try:
        name = goods.find_element(By.CSS_SELECTOR, 'div.Name_name__Wqn5R').text
        price = goods.find_element(By.CSS_SELECTOR, 'span.ui-LD-ZU').text
        href = goods.find_element(By.CSS_SELECTOR, 'a.ui-GPFV8').get_attribute('href')
        image = goods.find_element(By.CSS_SELECTOR, 'img.Img_image__w6r5R').get_attribute('src')
    except:
        print("Произошла ошибка при парсинге")
        continue

    parsed_data.append([name, price, href, image])

driver.quit()

with open('data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Название товара', 'Цена товара', 'Ссылка', 'Изображение'])
    writer.writerows(parsed_data)