import pytest

ROUTES = [
    ("Paris", "Buenos Aires"),
    ("Boston", "London"),
    ("San Diego", "New York"),
]


@pytest.fixture
def home(page, base_url):
    page.goto(base_url + "/")
    return page


def search(page, origin, destination):
    """Pick a route on the home page and submit the search."""
    page.select_option("select[name='fromPort']", origin)
    page.select_option("select[name='toPort']", destination)
    page.click("input[type='submit']")
