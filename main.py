from selenium import webdriver
from time import sleep
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
import os
import json

browser = webdriver.Chrome()

# Bước 1: mở domain trước (bắt buộc để set cookie)
browser.get("https://www.facebook.com/")
sleep(5)

# Bước 2: load cookies từ .env file

load_dotenv()
cookies = json.loads(os.getenv('FACEBOOK_COOKIES'))


for cookie in cookies:
    browser.add_cookie(cookie)

# Bước 3: reload lại trang để áp dụng cookie
browser.refresh()

input("Press Enter to exit...")

# sleep(10)

browser.close()

