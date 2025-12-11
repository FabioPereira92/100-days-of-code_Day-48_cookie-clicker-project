from selenium import webdriver
from selenium.webdriver.common.by import By
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")

time.sleep(2)

english = driver.find_element(By.ID, value="langSelect-EN")
english.click()

time.sleep(1)

cookie = driver.find_element(By.ID, value="bigCookie")

start = time.time()
absolute_start = start

while True:
    cookie.click()
    if time.time() > start + 5:
        money = int("".join(driver.find_element(By.ID, value="cookies").text.split()[0].split(",")))
        if money >= 12000:
            product_3 = driver.find_element(By.ID, value="product3")
            product_3.click()
        elif money >= 1100:
            product_2 = driver.find_element(By.ID, value="product2")
            product_2.click()
        elif money >= 100:
            product_1 = driver.find_element(By.ID, value="product1")
            product_1.click()
        elif money >= 15:
            product_0 = driver.find_element(By.ID, value="product0")
            product_0.click()
        start = time.time()
    if time.time() > absolute_start + 5 * 60:
        cookies_sec = driver.find_element(By.ID, value="cookies").text.split()[-1]
        print(f"cookies/second : {cookies_sec}")
        break


