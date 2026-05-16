from behave import given, when, then
from features.pages.base_page import BasePage


@given("I am on the reading list website")
def step_home(context):
    context.page.goto("https://tap-ht25-testverktyg.github.io/exam/")


@when('I navigate to "{view_name}"')
def step_navigate(context, view_name):
    BasePage(context.page).goto_view(view_name)


@then('I should see the "{view_name}" view')
def step_view_visible(context, view_name):
    BasePage(context.page).expect_text_visible(view_name)