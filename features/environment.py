import os
from playwright.sync_api import sync_playwright

BASE_URL = os.getenv("BASE_URL", "https://tap-ht25-testverktyg.github.io/exam/")
HEADLESS = os.getenv("HEADLESS", "false").lower() != "false"


def before_all(context):
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=HEADLESS)
    context.base_url = BASE_URL


def before_scenario(context, scenario):
    context.page = context.browser.new_page()
    context.page.goto(context.base_url)


def after_scenario(context, scenario):
    context.page.close()


def after_all(context):
    context.browser.close()
    context.playwright.stop()
