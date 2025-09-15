import time
from selenium.webdriver.common.by import By
import pytest
from selenium import webdriver
# from io import BytesIO
# from PIL import Image
# import pytesseract

# def yanzhen_made_fangshi(image_aaa):
#     pp = image_aaa.screenshot_as_png
#
#     img =Image.open(BytesIO(pp))
#
#     img = img.convert('L')
#     img = img.point(lambda x: 0 if x < 128 else 255 ,'1')
#
#     pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
#     cc = pytesseract.image_to_string(img,config='--psm 8 --oem 3 -c tessedit_char_whlelist=ABCDEFGHIJKLMNOPQRSDUVWXYZ0123456789')
#
#     return cc.strip()



# @pytest.fixture(scope='function')
# def getlogin():
#
#     print('准备启动浏览器')
#     # 使用webdriver-manager自动获取匹配的驱动
#     driver = webdriver.Edge()
#     driver.maximize_window()
#     # driver.get('http://112.124.23.149:7009/roncoo-pay-web-boss/login')
#     # driver.find_element(By.XPATH,'/html/body/div/div[2]/div[1]/form/div[2]/ul[1]/li[2]/input').send_keys('admin')
#     # driver.find_element(By.XPATH, '/html/body/div/div[2]/div[1]/form/div[2]/ul[2]/li[2]/input').send_keys('123456')
#     # time.sleep(10)
#     # driver.find_element(By.CLASS_NAME,'sub').click()
#     yield driver
#     driver.quit()

@pytest.fixture(scope='function')
def getdriver():

    driver=webdriver.Edge()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield  driver

    driver.quit()



