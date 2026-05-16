from behave import then, when
from features.pages.statistics_page import StatisticsPage


@when('I open statistics')
def step_open_statistics(context):
    StatisticsPage(context.page).open()


@then('the statistics page should contain "{text}"')
def step_statistics_contains(context, text):
    StatisticsPage(context.page).expect_statistic_text(text)

@then("the statistics counters should be visible")
def step_statistics_counters_visible(context):
    StatisticsPage(context.page).expect_statistics_visible()
