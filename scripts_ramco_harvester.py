# scripts/ramco_harvester.py
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def run_ramco_inventory_export(download_dir, username, password, portal_url):
    """
    Launches a headless browser to authenticate with Ramco ERP,
    navigates to the inventory ledger, and triggers a clean CSV dump.
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Configure silent downloads without manual file prompts
    chrome_options.add_experimental_option("prefs", {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    })
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        print("Navigating to Ramco ERP portal...")
        driver.get(portal_url)
        time.sleep(3)
        
        # Populate Login Fields
        driver.find_element(By.ID, "username_field_id").send_keys(username)
        driver.find_element(By.ID, "password_field_id").send_keys(password)
        driver.find_element(By.ID, "login_button_id").click()
        time.sleep(5)
        
        # Navigate to Part Status Ledger / Stock Query page
        # (Replace selectors with actual Ramco page elements)
        print("Opening inventory status ledger...")
        driver.find_element(By.LINK_TEXT, "Inventory Inquiry").click()
        time.sleep(4)
        
        # Click the Export Button
        print("Triggering ERP 'Export to CSV' routine...")
        export_button = driver.find_element(By.ID, "export_csv_btn_id")
        export_button.click()
        
        # Allow time for file assembly and system download stream
        time.sleep(10)
        print(f"CSV successfully harvested to: {download_dir}")
        
    except Exception as e:
        print(f"Automation Error encountered: {str(e)}")
    finally:
        driver.quit()

if __name__ == '__main__':
    print("Ramco Harvester blueprint initialized successfully.")
