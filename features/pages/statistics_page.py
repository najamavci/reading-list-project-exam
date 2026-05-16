from playwright.sync_api import expect
from features.pages.base_page import BasePage


class StatisticsPage(BasePage):
    def open(self) -> None:
        self.goto_view("Statistik")

    def expect_statistics_visible(self) -> None:
        expect(self.by_test_id("book-count")).to_be_visible()
        expect(self.by_test_id("stars-count")).to_be_visible()

    def expect_statistic_text(self, text: str) -> None:
        page_text = self.page.locator("body").inner_text().lower()

        if text.lower() == "favoriter":
            assert "hjärtmarkerat" in page_text
        else:
            assert text.lower() in page_text