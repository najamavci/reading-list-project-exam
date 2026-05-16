from behave import given, when, then

from features.pages.catalog_page import CatalogPage
from features.pages.my_books_page import MyBooksPage


@given("I am viewing the catalog")
def step_view_catalog(context):
    CatalogPage(context.page).open()


@then('I should see the book "{title}" in the catalog')
def step_see_book_in_catalog(context, title):
    CatalogPage(context.page).expect_book_visible(title)


@when('I favorite the book "{title}"')
def step_favorite_book(context, title):
    CatalogPage(context.page).toggle_favorite(title)


@when('I click the favorite button for "{title}" {times:d} times')
def step_click_favorite_multiple(context, title, times):
    page = CatalogPage(context.page)
    for _ in range(times):
        page.toggle_favorite(title)


@then('I should see "{title}" in my books')
def step_see_book_in_my_books(context, title):
    my_books = MyBooksPage(context.page)
    my_books.open()
    my_books.expect_book_visible(title)


@then('I should not see "{title}" in my books')
def step_not_see_book_in_my_books(context, title):
    my_books = MyBooksPage(context.page)
    my_books.open()
    my_books.expect_book_not_visible(title)