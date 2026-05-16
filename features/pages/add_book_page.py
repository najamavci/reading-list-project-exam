from playwright.sync_api import expect
from features.pages.base_page import BasePage


class AddBookPage(BasePage):
    def open(self) -> None:
        self.goto_view("Lägg till bok")

    def add_book(self, author: str, title: str) -> None:
        self.page.get_by_label("Titel").fill(title)
        self.page.get_by_label("Författare").fill(author)
        self.by_test_id("add-submit").click()

    def submit_empty_form(self) -> None:
        expect(self.by_test_id("add-submit")).to_be_disabled()

    def expect_validation_message(self) -> None:
        expect(self.by_test_id("add-submit")).to_be_disabled()

    def fill_only_title(self, title: str) -> None:
        self.page.get_by_label("Titel").fill(title)

    def fill_only_author(self, author: str) -> None:
         self.page.get_by_label("Författare").fill(author)

    def expect_add_button_disabled(self) -> None:
        expect(self.by_test_id("add-submit")).to_be_disabled()

    def fill_form(self, title: str, author: str) -> None:
        self.page.get_by_label("Titel").fill(title)
        self.page.get_by_label("Författare").fill(author)