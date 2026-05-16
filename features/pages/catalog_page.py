from playwright.sync_api import expect
from features.pages.base_page import BasePage


class CatalogPage(BasePage):
    def open(self) -> None:
        self.goto_view("Katalog")

    def expect_book_visible(self, title: str) -> None:
        expect(self.page.get_by_text(title, exact=False).first).to_be_visible()

    def book_card(self, title: str):
        # Each book is displayed as a card. The card contains the title and one heart button.
        return self.page.locator(".book").filter(
            has=self.page.get_by_text(title, exact=False)
        ).first

    def toggle_favorite(self, title: str) -> None:
        card = self.book_card(title)
        expect(card).to_be_visible()

        card.get_by_role("button").click()