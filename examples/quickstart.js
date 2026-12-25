// Run the Actor once and print the results.
//
// npm install
// export APIFY_TOKEN=<your token from https://console.apify.com/settings/integrations>
// node quickstart.js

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
