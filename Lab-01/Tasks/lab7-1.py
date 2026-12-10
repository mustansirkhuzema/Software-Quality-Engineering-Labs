from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com") 
time.sleep(3)
print("Website 1 Title:", driver.title)
print("Website 1 URL:  ", driver.current_url)
print("-" * 40)

driver.get("https://www.instagram.com") 
time.sleep(3)
print("Website 2 Title:", driver.title)
print("Website 2 URL:  ", driver.current_url)
print("-" * 40)

driver.get("https://www.linkedin.com")
time.sleep(3)
print("Website 3 Title:", driver.title)
print("Website 3 URL:  ", driver.current_url)
print("-" * 40)

driver.back()
time.sleep(3)
driver.back()
time.sleep(3)
print("Title after back() twice:", driver.title)
driver.forward()
time.sleep(2)
print("Title after forward() once:", driver.title)
time.sleep(2)
driver.quit()
print("browser closed")