from multiprocessing import context
from time import sleep

import driver
from selenium.webdriver.chrome import webdriver
from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.service import Service



def before_all(context):
    driver_path = r"C:\Users\DELL\Downloads\edgedriver_win64 (1)\msedgedriver.exe"
    service = Service(executable_path=driver_path)
    context.driver = webdriver.Edge(service=service)





def after_all(context):

    context.driver.close()

