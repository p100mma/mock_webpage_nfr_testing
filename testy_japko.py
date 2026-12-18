import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.webkit.launch(headless=True)
    context = browser.new_context(**playwright.devices["iPhone 13"])
    page = context.new_page()
    page.goto("https://pl.wikipedia.org/wiki/Brda")
    expect(page.get_by_text("Brda (niem. Brahe[1]) – rzeka")).to_be_visible()
    print("test text OK")
    page.get_by_role("button", name="Szukaj").click()
    expect(page.get_by_role("combobox", name="Przeszukaj Wikipedię")).to_be_empty()
    print("test treści searchbox - passed")
    page.get_by_role("link", name="Bydgoski Węzeł Wodny").click()
    expect(page.locator("#firstHeading").get_by_text("Bydgoski Węzeł Wodny")).to_be_visible()
    print("test heading - visible")

    # ---------------------
    context.close()
    browser.close()
    print("testy webkit , iPhone 13 - przeszło")


with sync_playwright() as playwright:
    run(playwright)

