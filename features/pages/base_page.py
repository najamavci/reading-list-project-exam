from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def by_test_id(self, test_id: str):
        return self.page.get_by_test_id(test_id)

    def goto_view(self, name: str) -> None:
        button = self.page.get_by_role("button", name=name, exact=True)

        if button.count() > 0:
            if button.is_disabled():
                return
            button.click()
            return

        raise AssertionError(f'Navigation button "{name}" was not found.')

    def expect_heading(self, text: str) -> None:
        expect(self.page.get_by_role("heading", name=text)).to_be_visible()

    def expect_text_visible(self, text: str) -> None:
        expect(self.page.get_by_text(text, exact=False)).to_be_visible()

    def expect_text_visible(self, text: str) -> None:
        expect(self.page.get_by_text(text, exact=False).first).to_be_visible()

    def expect_text_not_visible(self, text: str) -> None:
        expect(self.page.get_by_text(text, exact=False)).to_have_count(0)