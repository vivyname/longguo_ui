import logging
import os
import time
from selenium.common.exceptions import NoSuchFrameException,TimeoutException,WebDriverException
from Page.Page_pay import Page_pay
from Page.Page_login import Page_login
class Test_longguo():


    #龙果登录
    def test_login(self,getdriver):
        url=os.getenv('base_url')
        print(url)
        po=Page_login(getdriver)
        po.longguo_login(url)

    def test_pay(self,getdriver):
        url=os.getenv('base_url')
        po=Page_pay(getdriver)
        po.longguo_pay_luoji(url)









