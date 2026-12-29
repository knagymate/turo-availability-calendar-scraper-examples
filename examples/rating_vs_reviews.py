"""Does a Turo car's star rating predict how often it gets booked? Its review count?

A small, self-contained example for the Turo Availability Calendar Scraper on Apify.
It samples cars in one city, keeps the ones with a full year of history, and compares
occupancy by review-count group and by star-rating group. Public code only calls the
Actor through apify-client; it never touches how the scraper works.

Run:
    pip install "apify-client>=3"
    export APIFY_TOKEN=...          # from https://console.apify.com/account/integrations
    python rating_vs_reviews.py
"""
import os
from decimal import Decimal
from statistics import mean, median

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "location": "Austin, TX",   # any city; try "Las Vegas, NV", "Miami, FL", ...
    "minYear": 2016,
    "daysBack": 365,            # read the past year of each car's calendar
    "daysAhead": 1,
    "includeDays": False,       # we only need the summary fields
    "maxItems": 100,            # keep the first try small
}

# The run stops before it can cost more than 1 dollar, so a first try is safe.
run = client.actor("knagymate/turo-availability-calendar-scraper").call(
    run_input=run_input, max_total_charge_usd=Decimal("1.00"))

cars = [
    c for c in client.dataset(run.default_dataset_id).iterate_items()
    if c.get("rating") is not None and (c.get("pastDayCount") or 0) >= 360
]
print(f"{len(cars)} cars with a full year of history\n")


def show(title, groups):
    print(title)
    for label, rows in groups:
        occ = [c["pastOccupancyPercent"] for c in rows if c.get("pastOccupancyPercent") is not None]
        if occ:
            print(f"  {label:>10}: {len(occ):3d} cars | booked {mean(occ):4.0f}% of days "
                  f"| median {int(median([c['reviewCount'] for c in rows]))} reviews")
    print()


def review_bucket(c):
    n = c["reviewCount"]
    return "0-4" if n < 5 else "5-19" if n < 20 else "20-49" if n < 50 else "50-99" if n < 100 else "100+"


def rating_bucket(c):
    r = c["rating"]
    return "5.0" if r >= 5 else "4.9-4.99" if r >= 4.9 else "4.8-4.89" if r >= 4.8 else "<4.8"


order_rc = ["0-4", "5-19", "20-49", "50-99", "100+"]
order_rt = ["<4.8", "4.8-4.89", "4.9-4.99", "5.0"]
show("Occupancy by number of reviews (should climb):",
     [(b, [c for c in cars if review_bucket(c) == b]) for b in order_rc])
show("Occupancy by star rating (barely moves; a perfect 5.0 often books less):",
     [(b, [c for c in cars if rating_bucket(c) == b]) for b in order_rt])

# You are responsible for following Turo's terms and the privacy laws that apply to you.
