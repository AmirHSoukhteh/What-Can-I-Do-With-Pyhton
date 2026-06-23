from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Paths
WEB_DRIVER_PATH = "/home/amirhossein/Developer/geckodriver"
FIREFOX_PATH = "/home/amirhossein/apps/firefox/firefox-bin"

# Set up options
options = Options()
options.binary_location = FIREFOX_PATH

# Create service and driver
service = Service(executable_path=WEB_DRIVER_PATH)
driver = webdriver.Firefox(service=service, options=options)

def speed_test():

    driver.get("https://www.speedtest.net/")

    start = driver.find_element(By.XPATH, "/html/body/div[3]/div[1]/div[4]/div/div/div/div[2]/div[2]/div/div[2]/a/span[4]")
    start.click()
    time.sleep(120)

    operator = driver.find_element(By.CSS_SELECTOR, '.js-data-sponsor')
    operator_name = operator.text

    city = driver.find_element(By.CSS_SELECTOR, '.js-sponsor-name')
    city_name = city.text

    download = driver.find_element(By.XPATH, '/html/body/div[3]/div[1]/div[4]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[1]/div/div[2]/span')
    download_speed = download.text

    upload = driver.find_element(By.XPATH, '/html/body/div[3]/div[1]/div[4]/div/div/div/div[2]/div[2]/div/div[4]/div/div[3]/div/div/div[2]/div[1]/div[2]/div/div[2]/span')
    upload_speed = upload.text


    message = f"Hello, in {city_name}, {operator_name} has \n \t Download Speed is : {download_speed} Mbps \n \t Upload Speed is : {upload_speed} Mbps"

    return message

print(speed_test())
driver.quit()
