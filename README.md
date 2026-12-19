# Target Scraper API

Scrape Target with a JSON API. This repo has working Python examples for DataGuru's Target scraper APIs: Target Product Details and Target Product Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Target APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Target Product Details](#target-product-details) | Get product details from a Target.com product URL, including price, ratings, specifications, images and availability. | $0.0022 | [https://dataguru.cc/apis/target-product-details/](https://dataguru.cc/apis/target-product-details/) |
| [Target Product Search](#target-product-search) | Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications. | $0.0012 | [https://dataguru.cc/apis/target-product-search/](https://dataguru.cc/apis/target-product-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/target-scraper-api.git
cd target-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py target-product-details
```

## Examples

Every example covers all 2 Target APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O target.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Target Product Details

Get product details from a Target.com product URL, including price, ratings, specifications, images and availability.

- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/target-product-details/
- Documentation: https://dataguru.cc/documentation/target-product-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code (default US). |
| `product_url` | string | yes | Full Target product URL (e.g. https://www.target.com/p/.../-/A-93606140). |

**Response fields:** `tcin`, `dpci`, `upc`, `title`, `brand`, `url`, `breadcrumbs`, `category`, `price`, `rating`, `reviews`, `badges`, `description`, `specifications`, `wellness_attributes`, `images`, `videos`, `variants`, `protection_plans`, `promotions`, `shipping_and_returns`, `availability`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "https://www.target.com/p/apple-airpods-5-wireless-earbuds-with-active-noise-cancellation-and-wireless-charging-case/-/A-85978619"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "tcin": "85978609",
  "dpci": "057-10-8384",
  "upc": "195950543698",
  "title": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation",
  "brand": {
    "name": "Apple",
    "id": "5y3ej",
    "canonical_url": "https://www.target.com/b/apple/-/N-5y3ej"
  },
  "url": "https://www.target.com/p/ap2022-true-wireless-bluetooth-headphones/-/A-85978609",
  "breadcrumbs": [
    "Target",
    "Electronics & Tech",
    "Headphones",
    "Earbuds",
    "Wireless Earbuds"
  ],
  "category": {
    "parent_category_id": "fxg7i",
    "name": "Wireless Earbuds",
    "breadcrumbs": [
      {
        "canonical_url": "/",
        "category_id": "root",
        "name": "target"
      },
      {
        "canonical_url": "/c/electronics/-/N-5xtg6",
        "category_id": "5xtg6",
        "name": "Electronics & Tech"
      }
    ]
  },
  "price": {
    "formatted_current_price": "$149.99",
    "formatted_comparison_price": "$249.99",
    "current_retail_min": 149.99,
    "current_retail_max": 249.99,
    "reg_retail": 249.99,
    "price_type": "sale",
    "currency": "USD",
    "on_sale": true
  },
  "rating": {
    "average": 3.95,
    "count": 2950,
    "distribution": {
      "rating1": 654,
      "rating2": 76,
      "rating3": 74,
      "rating4": 129,
      "rating5": 2017
    },
    "secondary_averages": [
      {
        "id": "display",
        "label": "display",
        "range": 5,
        "type": "RATING",
        "value": 4.19
      },
      {
        "id": "ease of use",
        "label": "ease of use",
        "range": 5,
        "type": "RATING",
        "value": 4.19
      }
    ]
  },
  "reviews": {
    "review_count": 1078,
    "recommended_count": 460,
    "not_recommended_count": 211,
    "recommended_percentage": 68,
    "guest_reviews_summary": "Guests describe these earbuds as a versatile companion for music, podcasts, calls, workouts, commuting, studying, and everyday listening. Reviews highlight customizable ear tips, immersive audio, noise control, Apple device integration, and a compact charging case. Experiences with fit, sound, battery life, and reliability vary, so guests may want to consider their ear shape and preferred…",
    "pros": [],
    "cons": [],
    "overall_sentiment": "mixed"
  },
  "badges": [
    "Rarely returned",
    "Bestseller",
    "Noise canceling;True wireless;USB-C"
  ],
  "description": {
    "headline": "Apple AirPods Pro 3 Wireless Earbuds with Active Noise Cancellation",
    "bullet_descriptions": [
      "Weight: .1 Pounds",
      "Product Model: Apple AirPods Pro 3",
      "Water Resistance: Sweat-Resistant",
      "Ear Cushion Material: Silicone",
      "Electronics Features: Live Translation, Volume Control, Wireless Charging, Adjustable Ear Buds"
    ],
    "soft_bullets": [
      "WORLD’S BEST IN-EAR ACTIVE NOISE CANCELLATION—Reduces up to 2x more unwanted noise than AirPods Pro 2 so you can stay fully immersed in the moment.¹",
      "BREAKTHROUGH AUDIO PERFORMANCE—Experience breathtaking, three-dimensional audio with AirPods Pro 3. A new acoustic architecture delivers transformed bass, detailed clarity so you can hear every instrument, and stunningly vivid vocals.",
      "HEART RATE SENSING—Built-in heart rate sensing lets you track your heart rate and calories burned for up to 50 different workout types.² With iPhone, you have access to the Move ring, step count, and the new Workout Buddy,⁶ powered by Apple Intelligence.⁷",
      "LIVE TRANSLATION—Communicate across languages using Live Translation,³ enabled by Apple Intelligence.⁷ EXTENDED BATTERY LIFE—Get up to 8 hours of listening time with Active Noise Cancellation on a single charge.⁸ Or up to 10 hours in Transparency using the Hearing Aid feature.⁹",
      "SECURE IN-EAR FIT—All-new ear tips, now in five sizes, provide a more secure, personalized fit and better audio performance across the board.⁴"
    ],
    "downstream_description": "AirPods Pro 3. Up to 2x more Active Noise Cancellation than AirPods Pro 2.¹ Now with heart rate sensing,² Live Translation,³ longer battery life,⁴ and advancements in hearing health.⁵ Redesigned for a more secure fit.⁴Legal¹Testing conducted by Apple in July 2025 using AirPods Pro 3 paired with iPhone 16 with prerelease AirPods firmware and iOS 26. Noise reduction was tested in accordance with…",
    "downstream_description_html": "AirPods Pro 3. Up to 2x more Active Noise Cancellation than AirPods Pro 2.¹ Now with heart rate sensing,² Live Translation,³ longer battery life,⁴ and advancements in hearing health.⁵ Redesigned for a more secure fit.⁴<br /><br />Legal<br />¹Testing conducted by Apple in July 2025 using AirPods Pro 3 paired with iPhone 16 with prerelease AirPods firmware and iOS 26. Noise reduction was tested in…"
  },
  "specifications": {
    "Weight": ".1 Pounds",
    "Product Model": "Apple AirPods Pro 3",
    "Water Resistance": "Sweat-Resistant",
    "Ear Cushion Material": "Silicone",
    "Electronics Features": "Live Translation, Volume Control, Wireless Charging, Adjustable Ear Buds",
    "Connection Type": "USB-C",
    "Wireless Technology": "Bluetooth",
    "Package Quantity": "1",
    "Model name": "AirPods Pro 3",
    "Noise Canceling": "Noise Canceling",
    "Microphone": "Built-In Microphone",
    "Wireless Type": "True Wireless",
    "Metrics Measured": "Heart Rate",
    "Battery": "1 Non-Universal Lithium Ion, Required, Installed",
    "Warranty": "1 Year Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
  },
  "wellness_attributes": [
    {
      "name": "Bluetooth",
      "description": "A technology that allows devices to communicate with each other without cables or wires",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_9c3369a7-9e1c-4f62-becb-f0fb4cd9cd68"
    },
    {
      "name": "Noise Canceling",
      "description": "Reduces unwanted sounds using active noise control.",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_97642833-da6d-4c8e-9860-d4a6cda62970"
    },
    {
      "name": "Built-In Microphone",
      "description": "Comes with a microphone that is used for recording",
      "badge_url": "https://target.scene7.com/is/image/Target/GUEST_69e6bc10-ff55-4e62-9c7d-737e2c21b3b1"
    }
  ],
  "images": {
    "primary_image": "https://target.scene7.com/is/image/Target/GUEST_d1b8c229-751b-430b-a0fb-521d7777a784",
    "alternate_images": [
      "https://target.scene7.com/is/image/Target/GUEST_112e8d78-a07c-4a8a-a841-85fc9ec74750",
      "https://target.scene7.com/is/image/Target/GUEST_f3a125f2-334a-4871-b713-054555de7b1c",
      "https://target.scene7.com/is/image/Target/GUEST_1e10dacb-0d59-4b16-a0eb-563db99c6296",
      "https://target.scene7.com/is/image/Target/GUEST_24793365-6060-45b1-a188-f871585a1356",
      "https://target.scene7.com/is/image/Target/GUEST_77209af3-fde3-4d42-bd11-ddb36f624924"
    ],
    "all_images": [
      "https://target.scene7.com/is/image/Target/GUEST_d1b8c229-751b-430b-a0fb-521d7777a784",
      "https://target.scene7.com/is/image/Target/GUEST_112e8d78-a07c-4a8a-a841-85fc9ec74750",
      "https://target.scene7.com/is/image/Target/GUEST_f3a125f2-334a-4871-b713-054555de7b1c",
      "https://target.scene7.com/is/image/Target/GUEST_1e10dacb-0d59-4b16-a0eb-563db99c6296",
      "https://target.scene7.com/is/image/Target/GUEST_24793365-6060-45b1-a188-f871585a1356"
    ]
  },
  "videos": [
    {
      "video_title": "AC+ for Headphones (2025)",
      "video_url": "https://target.scene7.com/is/content/Target/GUEST_7ef6e6d3-ed28-4804-b70e-3f5925e35efd",
      "thumbnail_url": "https://target.scene7.com/is/image/Target/GUEST_7ef6e6d3-ed28-4804-b70e-3f5925e35efd",
      "duration": "42s",
      "mime_type": "video/mp4",
      "captions": [
        "https://target.scene7.com/is/content/Target/GUEST_678f8b29-6e53-457c-868f-3ca44db06cae"
      ]
    },
    {
      "video_title": "AC+ for AirPods Sept 2025",
      "video_url": "https://target.scene7.com/is/content/Target/GUEST_2ecb556a-1e75-44e6-8641-86141c8a1507",
      "thumbnail_url": "https://target.scene7.com/is/image/Target/GUEST_2ecb556a-1e75-44e6-8641-86141c8a1507",
      "duration": "44s",
      "mime_type": "video/mp4",
      "captions": [
        "https://target.scene7.com/is/content/Target/GUEST_52426522-bbd0-45dd-ba71-777a311e7899"
      ]
    }
  ],
  "variants": {
    "children_count": 0,
    "children": [],
    "variation_hierarchy": []
  },
  "protection_plans": [],
  "promotions": [
    {
      "promotion_id": "128784202",
      "description": "Apple AirPods Pro 3 Wireless Earbuds with ANC",
      "promotion_class": "No Discount",
      "channel": "online_and_store",
      "circle_offer": false
    },
    {
      "promotion_id": "584387474",
      "description": "Get the AirPods Pro 3 starting at $24/mo.",
      "promotion_class": "No Discount",
      "channel": "online_and_store",
      "circle_offer": false
    }
  ],
  "shipping_and_returns": {
    "return_policy_message": "This item must be returned within 14 days of the date it was purchased in store, delivered to the guest, delivered by a Shipt shopper, or picked up by the guest.",
    "return_policy_url": "https://www.target.com/help/articles/returns-exchanges/returns",
    "cart_add_on_threshold": 35.0,
    "handling": {
      "import_designation_description": "Imported"
    }
  },
  "availability": {
    "in_stock": true,
    "is_limited_time_offer": false,
    "fast_selling": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Target Product Search

Search Target.com by keyword and get matching products with titles, prices, ratings, review counts, images, and specifications.

- Endpoint: `POST https://api.dataguru.cc/api/v1/target/products/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/target-product-search/
- Documentation: https://dataguru.cc/documentation/target-product-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return. Default: `24`. |
| `location` | string | no | Two-letter country code (default US). |
| `query` | string | yes | Search keywords, e.g. "airpods" |

**Response fields:** `query`, `total_results`, `returned_results`, `source`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/target/products/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "airpods"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "airpods",
  "total_results": 24,
  "returned_results": 24,
  "source": "target_web_api",
  "results": [
    {
      "tcin": "80585769",
      "title": "Apple AirPods Max 2 - Midnight",
      "brand": "Apple",
      "url": "https://www.target.com/p/apple-airpods-max-160-2-160-midnight/-/A-80585769",
      "price": {
        "formatted_current_price": "$499.99",
        "formatted_comparison_price": "$549.99",
        "current_retail": 499.99,
        "reg_retail": 549.99,
        "price_type": "sale",
        "currency": "USD",
        "on_sale": true
      },
      "rating": 3.63,
      "reviews_count": 162,
      "image": "https://target.scene7.com/is/image/Target/GUEST_42c8aea9-c986-478e-97cb-9c900c281931",
      "badges": [],
      "bullet_descriptions": [
        "Weight: .85 Pounds",
        "Product Model: Apple AirPods Max 2 (2026)",
        "Water Resistance: No Water Resistance Rating",
        "Ear Cushion Material: Textile",
        "Electronics Condition: New"
      ],
      "specifications": {
        "Weight": ".85 Pounds",
        "Product Model": "Apple AirPods Max 2 (2026)",
        "Water Resistance": "No Water Resistance Rating",
        "Ear Cushion Material": "Textile",
        "Electronics Condition": "New",
        "Electronics Features": "Siri Built-in, Volume Control, Built-In Microphone, In-Ear Speaker",
        "Connection Type": "USB-C",
        "Wireless Technology": "Bluetooth",
        "Package Quantity": "1",
        "Compatible With": "Apple iOS",
        "Voice assistant built-in": "Siri Built-in",
        "Model name": "AirPods Max 2",
        "Noise Canceling": "Noise Canceling",
        "Microphone": "Built-In Microphone",
        "Maximum Battery Charge Life": "20 Hours",
        "Wireless Type": "True Wireless",
        "Battery": "1 Lithium Ion, Required, Installed",
        "Warranty": "1 Year Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
      },
      "dpci": "057-10-1513",
      "upc": "",
      "in_stock": true
    },
    {
      "tcin": "85811372",
      "title": "AppleCare+ for Airpods 2-Year Accidental Damage Coverage",
      "brand": "Apple",
      "url": "https://www.target.com/p/applecare-for-airpods-2-year-accidental-damage-coverage/-/A-85811372",
      "price": {
        "formatted_current_price": "$29.00",
        "formatted_comparison_price": "",
        "current_retail": 29.0,
        "reg_retail": 29.0,
        "price_type": "reg",
        "currency": "USD",
        "on_sale": false
      },
      "rating": 3.0,
      "reviews_count": 6,
      "image": "https://target.scene7.com/is/image/Target/GUEST_95b0fe01-f1c1-48fa-9161-1a17fbd4318a",
      "badges": [],
      "bullet_descriptions": [
        "Benefits: Protect Your Device With Coverage From Apple",
        "Support: Online",
        "Includes: Unlimited Repairs for Accidental Damage",
        "Minimum Qualifying Item Price: 1",
        "Maximum Qualifying Item Price: 3000"
      ],
      "specifications": {
        "Benefits": "Protect Your Device With Coverage From Apple",
        "Support": "Online",
        "Includes": "Unlimited Repairs for Accidental Damage",
        "Minimum Qualifying Item Price": "1",
        "Maximum Qualifying Item Price": "3000",
        "Service plan type": "AppleCare+",
        "Number of years protected": "2 Years"
      },
      "dpci": "262-05-2427",
      "upc": "",
      "in_stock": true
    },
    {
      "tcin": "1012000071",
      "title": "Vena For Apple Airpods 5 Case Cover, Airpods 4 Case Cover with Lock & Phone Stand Compatible with AirPods Case 4th Gen Wireless Charging, Clear Black",
      "brand": "Vena",
      "url": "https://www.target.com/p/vena-for-airpods-4-case-cover-tpu-with-auto-open-lock-compatible-with-apple-airpods-case-4th-generation-airpods-gen-4-case-clear-black/-/A-1012000071",
      "price": {
        "formatted_current_price": "$12.99",
        "formatted_comparison_price": "$17.32",
        "current_retail": 12.99,
        "reg_retail": 17.32,
        "price_type": "sale",
        "currency": "USD",
        "on_sale": true
      },
      "rating": 4.2,
      "reviews_count": 5,
      "image": "https://target.scene7.com/is/image/Target/GUEST_59c2f0e9-7b45-4cee-88eb-8716aa12b059",
      "badges": [],
      "bullet_descriptions": [
        "Model Compatibility: Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Dimensions (Overall): 1.17 inches (H) x 2.4 inches (W) x 2.07 inches (D)",
        "Weight: .06 pounds",
        "Electronics Features: Lightweight Design, Wireless Charging",
        "Compatible With: Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation"
      ],
      "specifications": {
        "Model Compatibility": "Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Dimensions (Overall)": "1.17 inches (H) x 2.4 inches (W) x 2.07 inches (D)",
        "Weight": ".06 pounds",
        "Electronics Features": "Lightweight Design, Wireless Charging",
        "Compatible With": "Apple AirPods 5, Apple AirPods 5 with Wireless Charging Case, Apple AirPods 4, Apple AirPods 4 with Active Noise Cancellation",
        "Package Quantity": "1",
        "Battery": "No Battery Used",
        "Warranty": "Lifetime Limited Warranty. To obtain a copy of the manufacturer's or supplier's warranty for this item prior to purchasing the item, please call Target Guest Services at 1-800-591-3869"
      },
      "dpci": "",
      "upc": "",
      "in_stock": true
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Target Product Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
