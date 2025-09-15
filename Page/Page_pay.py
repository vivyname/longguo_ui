import time
import os
from Base.Base import Base
from selenium.webdriver.common.by import By
from Page.Page_login import Page_login
class Page_pay(Page_login):
    #支付管理的定位
    url=os.getenv('base_url')
    #1.点击支付管理  class="collapsable"
    pay_manage_loc=(By.XPATH,'/html/body/div[1]/div[2]/div[2]/div[2]/div[9]')
    #2.点击 支付订单管理
    pay_order_loc=(By.XPATH,'//*[@id="sidebar"]/div[2]/div[10]/ul/li[2]/div/a')
    #3.输入商品编号 merchantNo class
    shop_number_loc=(By.XPATH,'/html/body/div[1]/div[3]/div/div[2]/div[2]/div[1]/form/div/table/tbody/tr[1]/td[1]/input')
    #4.输入用户名称 name merchantName
    user_name_loc=(By.XPATH,'/html/body/div[1]/div[3]/div/div[2]/div[2]/div[1]/form/div/table/tbody/tr[1]/td[2]/input')
    #4.输入商户订单号 name merchantOrderNo
    shop_order_loc=(By.XPATH,'/html/body/div[1]/div[3]/div/div[2]/div[2]/div[1]/form/div/table/tbody/tr[1]/td[3]/input')
    #5.点击下拉框架选择状态  name="status"  等待支付
    select_loc=(By.XPATH,'/html/body/div[1]/div[3]/div/div[2]/div[2]/div[1]/form/div/table/tbody/tr[1]/td[4]/select')
    #封装每个定位的方法
    def pay_manage(self):
        self.click(self.pay_manage_loc)
    def pay_order(self):
        self.click(self.pay_order_loc)
    def shop_number(self):
        self.send_key(self.shop_number_loc,'81539916062957510658')
    def user_name(self):
        self.send_key(self.user_name_loc,'mobile')
    def shop_order(self):
        self.send_key(self.shop_order_loc,'1757660748509')
    def select(self):
        self.select_index(self.select_loc,1)
    #业务逻辑
    def longguo_pay_luoji(self,url):
        self.longguo_login(url)
        self.pay_manage()
        self.pay_order()
        self.shop_number()
        self.user_name()
        self.shop_order()
        time.sleep(5)
        self.select()
