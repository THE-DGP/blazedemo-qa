"""Checks that describe how the site SHOULD behave.

Each is marked xfail because the behaviour was found to be wrong during
exploratory testing. If one starts passing, pytest reports XPASS:
the defect has been fixed and the mark can come off.
"""
import re

import pytest
from playwright.sync_api import expect

from conftest import search


def _price(text):
    match = re.search(r"\d+(?:\.\d+)?", text)
    return float(match.group()) if match else None


@pytest.mark.defect
@pytest.mark.xfail(reason="DEF-01: purchase page ignores the chosen route", strict=False)
def test_purchase_page_shows_the_route_that_was_searched(home):
    search(home, "Boston", "London")
    home.locator("input[type='submit']").first.click()
    expect(home.locator("h2")).to_contain_text("Boston")
    expect(home.locator("h2")).to_contain_text("London")


@pytest.mark.defect
@pytest.mark.xfail(reason="DEF-02: price on purchase page differs from flight chosen", strict=False)
def test_price_carries_through_from_flight_list(home):
    search(home, "Boston", "London")
    listed = _price(home.locator("table tbody tr").first.locator("td").last.inner_text())
    home.locator("input[type='submit']").first.click()
    shown = _price(home.get_by_text(re.compile(r"^Price:")).first.inner_text())
    assert shown == listed, f"listed {listed}, purchase page shows {shown}"


@pytest.mark.defect
@pytest.mark.xfail(reason="DEF-03: no validation on the payment form", strict=False)
def test_empty_payment_form_is_rejected(home):
    search(home, "Boston", "London")
    home.locator("input[type='submit']").first.click()
    home.click("input[type='submit']")  # submit with every field empty
    expect(home).not_to_have_url(re.compile(r"confirmation\.php"))


@pytest.mark.defect
@pytest.mark.xfail(reason="DEF-04: card number not validated", strict=False)
def test_invalid_card_number_is_rejected(home):
    search(home, "Boston", "London")
    home.locator("input[type='submit']").first.click()
    home.fill("#inputName", "Test Passenger")
    home.fill("#creditCardNumber", "not-a-card")
    home.click("input[type='submit']")
    expect(home).not_to_have_url(re.compile(r"confirmation\.php"))
