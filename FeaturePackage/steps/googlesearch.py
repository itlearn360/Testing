from behave import *
from selenium.webdriver.common.by import By


@given('I open Google "{open_website}"')
def step_impl(context,open_website):
    context.driver.get(open_website)



@when(u'I search for "{search}"')
def step_impl(context,search):
    context.driver.find_element(By.NAME, 'q').send_keys(search)




@then(u'Click the google search button')
def step_impl(context):
    context.driver.find_element(By.NAME, 'btnK').submit()

