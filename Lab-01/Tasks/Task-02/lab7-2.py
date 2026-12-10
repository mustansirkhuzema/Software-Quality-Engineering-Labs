import time
from selenium import webdriver

driver = webdriver.Chrome()
driver.maximize_window()
print(f"[Step 1] Chrome launched and maximized. Window size: {driver.get_window_size()}")

try:
    
    driver.get("https://www.linkedin.com")
    time.sleep(2)
    print(f"[Step 2] First site -> Title: '{driver.title}' | URL: {driver.current_url}")

    
    driver.get("https://www.youtube.com")
    time.sleep(2)
    print(f"[Step 3] Second site -> Title: '{driver.title}' | URL: {driver.current_url}")

    
    driver.back()
    time.sleep(2)
    print(f"[Step 4] After back() -> Current Title: '{driver.title}'")

    
    driver.forward()
    time.sleep(2)
    print(f"[Step 5] After forward() -> Current Title: '{driver.title}'")

    
    driver.refresh()
    time.sleep(2)
    print(f"[Step 6] After refresh() -> Current Title: '{driver.title}'")

finally:
    # 7. Close the browser using quit()
    time.sleep(2)
    driver.quit()
    print("[Step 7] Browser closed using quit().")

