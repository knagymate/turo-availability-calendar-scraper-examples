# Turo Calendar Scraper: Python & JavaScript examples

Download the booking calendar of any car on Turo as JSON, CSV or Excel: which days were taken, what each day cost, and how that changed month by month.

Turo is a car sharing marketplace where private owners and small companies rent out their own cars.

These examples use the [Turo Availability Calendar Scraper](https://apify.com/knagymate/turo-availability-calendar-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Turo.

## What you get

- **Every day of the calendar** with its price and availability (`days[].date`, `days[].price`, `days[].isAvailable`)
- **Past occupancy** in percent (`pastOccupancyPercent`)
- **Occupancy and prices by month** (`months[].occupancyPercent`, `months[].averagePrice`)
- **Upcoming occupancy** for the next 30 and 90 days (`next30DaysOccupancyPercent`, `next90DaysOccupancyPercent`)
- **Booking value estimate** for the past days, before Turo's share (`estimatedPastRevenue`)
- **History back to the listing date**, often several years (`daysBack`, `listedDate`)
- **Lowest, average and highest daily price** (`pastMinPrice`, `pastAveragePrice`, `pastMaxPrice`)
- **Car details**: make, model, model year, trim, rating and completed trips (`make`, `model`, `year`, `trim`, `rating`, `completedTrips`)
- **Filters** by make, model and model year (`makes`, `models`, `minYear`, `maxYear`)

[FIELDS.md](FIELDS.md) describes every input and output field, with types, defaults and allowed values. [sample/sample.csv](sample/sample.csv) has 20 real rows. It has no car or host IDs, names, links, photos or coordinates.

## Who it is for

- **People buying a car to rent out:** compare how often models were taken in your city, and at what price, before you pay for one
- **Turo hosts:** see on which days similar cars nearby are taken, and price your own free days
- **Fleet managers and rental companies:** follow how fast the next 30 days fill up in each market
- **Analysts and journalists:** study seasons, events and price changes with daily data

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

Needs Python 3.10 or newer: `apify-client` 3 doesn't install on older versions, such as the Python 3.9 that comes with macOS.

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "location": "Phoenix, AZ",
    "makes": [
        "Toyota"
    ],
    "models": [
        "Corolla"
    ],
    "daysBack": 365,
    "daysAhead": 30,
    "includeDays": False,
    "maxItems": 25
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/turo-availability-calendar-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("year"), item.get("make"), item.get("model"), item.get("pastOccupancyPercent"), item.get("estimatedPastRevenue"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  location: "Phoenix, AZ",
  makes: [
    "Toyota"
  ],
  models: [
    "Corolla"
  ],
  daysBack: 365,
  daysAhead: 30,
  includeDays: false,
  maxItems: 25
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/turo-availability-calendar-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.year, item.make, item.model, item.pastOccupancyPercent, item.estimatedPastRevenue);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

### Does the star rating predict bookings?

[`rating_vs_reviews.py`](examples/rating_vs_reviews.py) samples cars in one city, keeps the ones with a full year of history, and groups them by number of reviews and by star rating. On Turo almost every car sits near five stars, so the star rating barely tracks how often a car is booked — the number of reviews tracks it far better. The run stops before it can cost more than one dollar.

```bash
cd examples
python rating_vs_reviews.py
```

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. Every example stops at 50 cars or fewer.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Compare cars before you buy one | One year of occupancy and booking value for Nissan Sentras in Atlanta. Run it again with another model and compare. | [compare-cars-before-buying.json](examples/compare-cars-before-buying.json) | [Run it](https://apify.com/knagymate/turo-availability-calendar-scraper) |
| Price your own car | Day-by-day prices and free days of Tesla Model 3s in Denver for the next 60 days. | [price-your-own-car.json](examples/price-your-own-car.json) | [Run it](https://apify.com/knagymate/turo-availability-calendar-scraper) |
| Find the slow months | Three years of monthly occupancy and prices for Jeep Wranglers in Honolulu. | [find-slow-months.json](examples/find-slow-months.json) | [Run it](https://apify.com/knagymate/turo-availability-calendar-scraper) |
| Track the booking pace | Share of the next 30 and 90 days already taken in Miami. Put it on a weekly schedule to see the pace. | [booking-pace.json](examples/booking-pace.json) | [Run it](https://apify.com/knagymate/turo-availability-calendar-scraper) |
| Watch prices around an event | Daily prices in Los Angeles for the next 75 days, from the Actor's day-by-day calendar. Look for the days when hosts raise them. | [event-prices.json](examples/event-prices.json) | [Run it](https://apify.com/knagymate/turo-availability-calendar-scraper) |

## Integrations

- **Make, Zapier and n8n**: send `next30DaysOccupancyPercent` of similar cars to Google Sheets or Slack every week.
- **Google Sheets and Excel**: turn `months` into a seasonality table for your city.
- **Apify API**: start runs and read results from your own code, as in the scripts above.
- **AI agents**: let an assistant start the Actor and read the results through the [Apify MCP server](https://mcp.apify.com).

## FAQ

**What are the limits?** One city per run, or a list of Turo URLs and vehicle IDs. The Actor returns 100 cars by default; `maxItems` changes that. Turo opens the calendar up to a year ahead.

**Does a taken day mean a booked day?** Not always. Turo shows a booking and a day that the host blocked in the same way, so occupancy and booking value are upper limits.

**Is this what a host earns?** No. `estimatedPastRevenue` adds up the calendar prices of the taken days. Turo's share, insurance, cleaning and the car itself are not deducted.

**How far back does the history go?** To the day the car was listed on Turo. Set `daysBack` to a large number such as 5000 to get all of it.

**Are the prices the ones guests pay?** They are the daily prices in the calendar, without trip fees, so guests pay more than this.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Turo and with the privacy laws that apply to you, especially if you store fields marked as personal in FIELDS.md.

## Related Actors by the same author

- [Turo.com Vehicle Listings Scraper](https://apify.com/knagymate/apify-turo-scraper): cars by place and dates, with the prices guests see.

## Support

Found a bug or need another field? Open an issue on the [Issues tab of the Actor](https://apify.com/knagymate/turo-availability-calendar-scraper/issues). The [Store page](https://apify.com/knagymate/turo-availability-calendar-scraper) also shows the current price.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
