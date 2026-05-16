from behave import given, when, then, use_step_matcher

from features.pages.add_book_page import AddBookPage
from features.pages.catalog_page import CatalogPage


use_step_matcher("parse")


@given("I am viewing the add book form")
def step_add_form(context):
    AddBookPage(context.page).open()


@when('I add a book with author "{author}" and title "{title}"')
def step_add_book(context, author, title):
    AddBookPage(context.page).add_book(author, title)


@then('the book "{title}" should be available in the catalog')
def step_book_available(context, title):
    CatalogPage(context.page).open()
    CatalogPage(context.page).expect_book_visible(title)


use_step_matcher("re")


@when(r'I fill the add book form with title "(?P<title>.*)" and author "(?P<author>.*)"')
def step_fill_add_book_form(context, title, author):
    AddBookPage(context.page).fill_form(title, author)


use_step_matcher("parse")


@then("the add book button should be disabled")
def step_add_button_disabled(context):
    AddBookPage(context.page).expect_add_button_disabled()