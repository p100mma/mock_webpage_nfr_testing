
import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://pl.wikipedia.org/wiki/Brda")
    page.get_by_text("Brda została odnotowana w").click()
    expect(page.locator("#mw-content-text")).to_contain_text("Brda została odnotowana w dokumentach pisanych w XIII wieku jako Dbra, co oznaczało kiedyś ‛dół, jamę, dolinę, wąwóz’, później ‛dolinę z wodą’. Podobne znaczenie miał w języku staropolskim wyraz debrza – ‛zarośnięty, wypłukany i pogłębiony wodą wąwóz’. Nazwy te dobrze oddawały charakter rzeki, głęboko wciętej w wysoczyzny morenowe i sandrowe[3].")
    print("test treści tekstu: przesło")
    expect(page.get_by_role("searchbox", name="Przeszukaj Wikipedię")).to_be_empty()
    print("test treści searchox: OK")
    page.get_by_role("link", name="Wyświetl historię").click()
    expect(page.locator("#mw-oldid-74080088")).not_to_be_checked()
    print("test checkboxa: ( )  OK")

    # ---------------------
    context.close()
    browser.close()
    print("chromium -- ok")

def run_ff(playwright: Playwright) -> None:
    browser = playwright.firefox.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://pl.wikipedia.org/wiki/Brda")
    page.get_by_text("Brda została odnotowana w").click()
    expect(page.locator("#mw-content-text")).to_contain_text("Brda została odnotowana w dokumentach pisanych w XIII wieku jako Dbra, co oznaczało kiedyś ‛dół, jamę, dolinę, wąwóz’, później ‛dolinę z wodą’. Podobne znaczenie miał w języku staropolskim wyraz debrza – ‛zarośnięty, wypłukany i pogłębiony wodą wąwóz’. Nazwy te dobrze oddawały charakter rzeki, głęboko wciętej w wysoczyzny morenowe i sandrowe[3].")
    print("test treści tekstu: przesło")
    expect(page.get_by_role("searchbox", name="Przeszukaj Wikipedię")).to_be_empty()
    print("test treści searchox: OK")
    page.get_by_role("link", name="Wyświetl historię").click()
    expect(page.locator("#mw-oldid-74080088")).not_to_be_checked()
    print("test checkboxa: ( )  OK")

    # ---------------------
    context.close()
    browser.close()
    print("firefox -- ok")

with sync_playwright() as playwright:
    run(playwright)
    run_ff(playwright)

