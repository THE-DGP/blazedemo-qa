"""Light load test of the booking journey.

BlazeDemo is a public practice site run for load-testing demos, but keep runs
small and short, for example:
    locust -f load/locustfile.py --headless -u 10 -r 2 -t 1m \
        --host https://blazedemo.com --csv report/load
"""
import random

from locust import HttpUser, between, task

ROUTES = [("Paris", "Buenos Aires"), ("Boston", "London"), ("San Diego", "New York")]


class Passenger(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def browse(self):
        self.client.get("/", name="home")

    @task(2)
    def search(self):
        origin, destination = random.choice(ROUTES)
        self.client.post("/reserve.php", data={"fromPort": origin, "toPort": destination},
                         name="search")

    @task(1)
    def book(self):
        origin, destination = random.choice(ROUTES)
        self.client.post("/reserve.php", data={"fromPort": origin, "toPort": destination},
                         name="search")
        self.client.post("/purchase.php", data={"fromPort": origin, "toPort": destination},
                         name="choose flight")
        with self.client.post("/confirmation.php", data={"inputName": "Load Test"},
                              name="pay", catch_response=True) as response:
            if "Thank you" not in response.text:
                response.failure("confirmation text missing")
