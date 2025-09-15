import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
class Base():

    # 初始化
    def __init__(self,driver:WebDriver):
        self.driver=driver
    # 连接网址
    def open_url(self,url):
        self.driver.get(url)
    # 定位元素
    def find_element(self,loc) -> WebElement:
        try:
            return WebDriverWait(self.driver,20,0.5).until(EC.presence_of_element_located(loc))
        except Exception as e:
            print("定位失败:",e)
            time_str=time.strftime('%Y%m%d%H%M%S',time.localtime())
            self.driver.save_screenshot(f'./img/{time_str}.png')
    # 点击
    def click(self,loc):
        self.find_element(loc).click()
    # 输入
    def send_key(self,loc,word):
        self.find_element(loc).send_keys(word)
    # 获取文本信息
    def  get_text(self,loc):
        return self.find_element(loc).text
    # 获取值
    def get_value(self,loc,value):
        return self.find_element(loc).get_attribute(value)
    # 下拉框架
    def select_index(self,loc,index):
        Select(self.find_element(loc)).select_by_index(index)
    def select_value(self,loc,value):
        Select(self.find_element(loc)).select_by_value(value)
    def select_text(self,loc,text):
        Select(self.find_element(loc)).select_by_visible_text(text)

    # 进行iframe
    def iframe(self,loc):
        self.driver.switch_to.frame(loc)
    # 退出iframe框架
    def out_iframe(self):
        self.driver.switch_to.parent_frame()

    # 弹窗----同意
    def alter_window(self):
        # 点击确认
        self.driver.switch_to.alert.accept()
    # 弹窗——取消
    def alter_dismiss_window(self):
        self.driver.switch_to.alert.dismiss()
    # 在弹窗中输入内容
    def alter_send_key_window(self,word):
        self.driver.switch_to.alert.send_keys(word)

    # 切换窗口
    def switch_to_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    # 滚动条
    def scroll_to_x(self,x):
        self.driver.execute_script(f'window.scrollTo(0,{x})')
    # 滚动到底部
    def scroll_to_bottom(self):
        self.driver.execute_script('window.scrollTo(0,document.body.scrollHeight)')
    # 返回上一个页面
    def back_page(self):
        self.driver.back()
    # 刷新浏览器
    def refresh(self):
        self.driver.refresh()
    # 键盘事件----回车
    def key(self,loc,key):
        self.find_element(loc).send_keys(Keys.ENTER,key)  








