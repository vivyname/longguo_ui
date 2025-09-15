import os
import time

from selenium.webdriver.common.by import By

from Base.Base import Base
class Page_login(Base):

    #账号  name="loginName"
    name_loc=(By.NAME,'loginName')
    #密码   name="roncooPwd"
    pwd_loc=(By.NAME,'roncooPwd')
    #输入码等待时间
    #登录   class="sub"
    login_btn_loc=(By.CLASS_NAME,'sub')
    #断言
    dy_loc=(By.XPATH,'/html/body/div[1]/div[1]/div/ul[1]')
    #账号
    def name(self):
        self.send_key(self.name_loc,'admin')

    #密码
    def pwd(self):
        self.send_key(self.pwd_loc,'123456')
    #等待时间，
    #点击登录
    def login_btn(self):
        self.click(self.login_btn_loc)
    def dy(self):
        return self.get_text(self.dy_loc)
    def longguo_login(self,url):
        # print(self.url)
        self.open_url(url)
        self.name()
        self.pwd()
        time.sleep(10)
        self.login_btn()
        #断言
        print(self.dy())
        assert '退出系统' == self.dy()
        