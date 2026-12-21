from time import sleep

from selenium.webdriver.chrome import webdriver
from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
#from steps import enviroment
from selenium.webdriver.edge.service import Service


@given(u'when user in launch page with login page is displayed')
def step_impl(context):

    #driver_path = r"C:\Users\DELL\Downloads\edgedriver_win64 (1)\msedgedriver.exe"
    #service = Service(executable_path=driver_path)
    #context.driver = webdriver.Edge(service=service)
    context.driver.get("https://practicetestautomation.com/practice-test-login/")

@when(u'user enters in user name in user name field')
def step_impl(context):
    context.driver.find_element(By.ID, "username").send_keys("student")


@when(u'user enters the password in the password field')
def step_impl(context):
    context.driver.find_element(By.ID, "password").send_keys("Password123")



@when(u'user clicks on the submit button and logged in successfully')
def step_impl(context):

   context.driver.find_element(By.ID, "submit").click()



@when(u'user clicks on the submit button and user notlogged in not successfully error message displayed')
def step_impl(context):
    context.driver.find_element(By.ID, "username").send_keys("studentwwew")
    context.driver.find_element(By.ID, "password").send_keys("paswieiwi")
    context.driver.find_element(By.ID, "submit").click()
    sleep(1)
    context.driver.execute_script("window.scrollTo(0,450)")
    sleep(2)


@when(u'user not enters in user name in user name field')
def step_impl(context):
    context.driver.find_element(By.ID, "username").send_keys(" ")


@when(u'user not enters the password in the password field')
def step_impl(context):
    context.driver.find_element(By.ID, "password").send_keys(" ")


@when(u'user clicks on the submit button and user not logged in successfully error message displayed')
def step_impl(context):
    context.driver.find_element(By.ID, "submit").click()
    sleep(1)
    context.driver.execute_script("window.scrollTo(0,450)")
    sleep(2)


@when(u'user enters invalid user name in user name field')
def step_impl(context):
     context.driver.find_element(By.ID, "username").send_keys("student32323")

@when(u'user enters the invalid password in the password field')
def step_impl(context):
     context.driver.find_element(By.ID, "password").send_keys("passwieiijdk")

