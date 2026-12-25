# Input and output fields of the Turo Availability Calendar Scraper

The names are the same as in the Actor on Apify.

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `location` | string | – | City, airport or address to search for cars, e.g. Los Angeles, CA, London or JFK. Not used when Turo URLs or vehicle IDs are set below. |
| `startUrls` | array | – | Turo vehicle pages (https://turo.com/us/en/suv-rental/.../2759408) or search result pages (https://turo.com/us/en/search?...), copied from your browser. The filters of a search page are kept. Overrides the location. |
| `vehicleIds` | array | – | Turo vehicle IDs, the number at the end of a vehicle page URL. Overrides the location. |
| `maxItems` | integer | `100` | Maximum number of vehicles to return in the whole run. At least 1. |
| `daysBack` | integer | `90` | Number of past days to return, up to yesterday. The calendar of a car starts on the day it was listed on Turo, so use a large number, e.g. 5000, to get all of it. At least 0. |
| `daysAhead` | integer | `90` | Number of upcoming days to return, starting with today. Turo opens the calendar a year ahead. From 1 to 365. |
| `includeDays` | boolean | `true` | Return the price and availability of each day in the days list. Turn it off if the totals and the monthly summary are enough. |
| `makes` | array | – | Only cars of these makes, e.g. Tesla or Toyota. |
| `models` | array | – | Only these models of the makes above, e.g. Model 3 or Corolla. |
| `minYear` | integer | – | Oldest model year. At least 1900. |
| `maxYear` | integer | – | Newest model year. At least 1900. |

## Output

`a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened. A value the site does not show is `null` or empty.
Fields marked **personal** can identify a person, so they have no example here. Leave them out of your export if you don't need them.

| Field | Type | Description | Example |
|---|---|---|---|
| `vehicleId` | integer | Turo vehicle ID | **personal** |
| `name` | string | Name of the listing on Turo | **personal** |
| `url` | string | Link to the vehicle page on Turo | **personal** |
| `make` | string | Make | `Jeep` |
| `model` | string | Model | `Cherokee` |
| `year` | integer | Model year | `2016` |
| `trim` | string | Trim level, null if the host did not set it | `Latitude` |
| `vehicleType` | string | Turo vehicle type, e.g. CAR, SUV, TRUCK | `SUV` |
| `imageUrl` | string | Main photo | **personal** |
| `city` | string | City of the car's home location | `Denver` |
| `state` | string | State or region | `CO` |
| `country` | string | Two-letter country code | `US` |
| `latitude` | number | Approximate latitude, as published by Turo | **personal** |
| `longitude` | number | Approximate longitude, as published by Turo | **personal** |
| `timeZone` | string | Time zone of the car; decides which day is today | `America/Denver` |
| `rating` | number | Average guest rating, 1–5, null without ratings | `5` |
| `reviewCount` | integer | Number of reviews | `17` |
| `completedTrips` | integer | Number of trips since the car was listed | `18` |
| `listedDate` | string | Day the car was listed on Turo | **personal** |
| `isListed` | boolean | false if the host has paused the listing: its free days cannot be booked | `true` |
| `hostId` | integer | Turo host ID | **personal** |
| `hostName` | string | Public name of the host | **personal** |
| `hostUrl` | string | Link to the host's profile | **personal** |
| `isAllStarHost` | boolean | Whether the host is an All-Star Host | `true` |
| `calendarFrom` | string | First day of the calendar: daysBack days ago, or listedDate if that is later | `2026-10-21` |
| `calendarUntil` | string | Last day of the calendar | `2027-02-17` |
| `priceCurrency` | string | Currency of every price, e.g. USD | `USD` |
| `pastDayCount` | integer | Number of past days returned, up to yesterday | `60` |
| `pastUnavailableDayCount` | integer | Past days on which the car was booked or blocked by the host | `35` |
| `pastOccupancyPercent` | number | Share of past days that were booked or blocked, 0–100. null without past days | `58.3` |
| `pastAveragePrice` | number | Average daily price of the past days | `40.45` |
| `pastMinPrice` | number | Lowest daily price of the past days | `30` |
| `pastMaxPrice` | number | Highest daily price of the past days | `64` |
| `estimatedPastRevenue` | number | Estimate: the sum of the daily prices of the unavailable past days. It includes days the host blocked, and Turo's share is not deducted | `1350` |
| `upcomingDayCount` | integer | Number of upcoming days returned, from today | `60` |
| `upcomingUnavailableDayCount` | integer | Upcoming days already booked or blocked by the host | `37` |
| `upcomingOccupancyPercent` | number | Share of upcoming days already booked or blocked, 0–100 | `61.7` |
| `upcomingAveragePrice` | number | Average daily price of the upcoming days | `48.97` |
| `upcomingMinPrice` | number | Lowest daily price of the upcoming days | `34` |
| `upcomingMaxPrice` | number | Highest daily price of the upcoming days | `94` |
| `next30DaysOccupancyPercent` | number | Same for the next 30 days, null if daysAhead is below 30 | `80` |
| `next90DaysOccupancyPercent` | number | Same for the next 90 days, null if daysAhead is below 90 |  |
| `months` | array | Summary of each month, limited to the days between calendarFrom and calendarUntil |  |
| `months[].month` | string | Month, YYYY-MM | `2026-10` |
| `months[].dayCount` | integer | Days of the month in the calendar | `11` |
| `months[].unavailableDayCount` | integer | Days booked or blocked by the host | `7` |
| `months[].occupancyPercent` | number | Share of days booked or blocked, 0–100 | `63.6` |
| `months[].averagePrice` | number | Average daily price | `42.27` |
| `months[].minPrice` | number | Lowest daily price | `36` |
| `months[].maxPrice` | number | Highest daily price | `50` |
| `days` | array | Every day of the calendar, null if includeDays is off |  |
| `days[].date` | string | Day, YYYY-MM-DD | `2026-10-21` |
| `days[].price` | number | Daily price set for the day, without trip fees | `40` |
| `days[].isAvailable` | boolean | false if the car is booked or blocked by the host for the whole day | `true` |
| `days[].priceSource` | string | OWNER: price saved for that day. DYNAMIC: automatic price. DEFAULT: no price was saved for that day, so Turo gives the current base price of the car | `OWNER` |
| `scrapedAt` | string | Time of scraping, ISO 8601 UTC | `2026-12-20T11:36:48Z` |
