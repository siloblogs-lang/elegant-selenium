from selenium import webdriver

driver1 = webdriver.Chrome()
# driver2 = webdriver.Chrome()

driver1.execute_script('window.open("https://google.com", "_blank")')
driver1.execute_script('window.open("https://yahoo.com", "_blank")')
