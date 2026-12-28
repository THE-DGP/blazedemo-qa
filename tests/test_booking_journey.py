"""Happy-path checks for the core booking journey:
search -> choose flight -> pay -> confirmation."""
import re

import pytest
from playwright.sync_api import expect

from conftest import ROUTES, search


@pytest.mark.smoke
def test_home_page_loads(home):
    expect(home).to_have_title(re.compile("BlazeDemo"))
    expect(home.locator("select[name='fromPort']")).to_be_visible()
    expect(home.locator("select[name='toPort']")).to_be_visible()


@pytest.mark.smoke
@pytest.mark.parametrize("origin,destination", ROUTES)
def test_search_lists_flights_for_route(home, origin, destination):
    search(home, origin, destination)
    expect(home).to_have_url(re.compile(r"reserve\.php"))
    expect(home.locator("h3")).to_contain_text(f"{origin} to {destination}")
    assert home.locator("table tbody tr").count() > 0, "no flights listed"


@pytest.mark.smoke
def test_full_purchase_reaches_confirmation(home):
    search(home, "Boston", "London")
    home.locator("input[type='submit']").first.click()  # Choose This Flight
    expect(home).to_have_url(re.compile(r"purchase\.php"))

    home.fill("#inputName", "Test Passenger")
    home.fill("#address", "1 Test Street")
    home.fill("#city", "Manchester")
    home.fill("#state", "Greater Manchester")
    home.fill("#zipCode", "M90 1QX")
    home.fill("#creditCardNumber", "4111111111111111")
    home.fill("#nameOnCard", "Test Passenger")
    home.click("input[type='submit']")  # Purchase Flight

    expect(home).to_have_url(re.compile(r"confirmation\.php"))
    expect(home.locator("h1")).to_contain_text("Thank you for your purchase")
