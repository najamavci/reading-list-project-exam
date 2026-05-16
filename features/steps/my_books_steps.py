from behave import given, then
from features.pages.my_books_page import MyBooksPage


@given("I am viewing my books")
def step_view_my_books(context):
    MyBooksPage(context.page).open()


@then("I should see an empty my books message")
def step_empty_my_books(context):
    MyBooksPage(context.page).expect_empty_message()