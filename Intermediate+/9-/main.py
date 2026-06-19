from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options

# Paths
WEB_DRIVER_PATH = "/home/amirhossein/Developer/geckodriver"
FIREFOX_PATH = "/home/amirhossein/apps/firefox/firefox-bin"

# Set up options
options = Options()
options.binary_location = FIREFOX_PATH

# Create service and driver
service = Service(executable_path=WEB_DRIVER_PATH)
driver = webdriver.Firefox(service=service, options=options)

# Your code
driver.get("https://www.amazon.com")
print(driver.title)

driver.quit()
