from playwright.sync_api import expect
from features.pages.base_page import BasePage


class MyBooksPage(BasePage):
    def open(self) -> None:
        self.goto_view("Mina böcker")

    def expect_book_visible(self, title: str) -> None:
        expect(self.page.get_by_text(title, exact=False).first).to_be_visible()

    def expect_book_not_visible(self, title: str) -> None:
        expect(self.page.get_by_text(title, exact=False)).to_have_count(0)

    def expect_empty_message(self) -> None:
        expect(
            self.page.get_by_text(
                "När du valt, kommer dina favoritböcker att visas här.",
                exact=False,
            )
        ).to_be_visible()