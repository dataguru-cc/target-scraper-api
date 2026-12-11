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
  "tcin": "string",
  "dpci": "string",
  "upc": "string",
  "title": "string",
  "brand": {
    "name": "string",
    "id": "1234567890",
    "canonical_url": "https://example.com/..."
  },
  "url": "https://example.com/...",
  "breadcrumbs": [
    "string"
  ],
  "category": {
    "parent_category_id": "1234567890",
    "name": "string",
    "breadcrumbs": [
      {
        "canonical_url": "https://example.com/...",
        "category_id": "1234567890",
        "name": "string"
      }
    ]
  },
  "price": {
    "formatted_current_price": "string",
    "formatted_comparison_price": "string",
    "current_retail_min": 0.0,
    "current_retail_max": 0.0,
    "reg_retail": 0.0,
    "price_type": "string",
    "currency": "USD",
    "on_sale": false
  },
  "rating": {
    "average": 0.0,
    "count": 0,
    "distribution": {},
    "secondary_averages": [
      {}
    ]
  },
  "reviews": {
    "review_count": 0,
    "recommended_count": 0,
    "not_recommended_count": 0,
    "recommended_percentage": 0,
    "guest_reviews_summary": "string",
    "pros": [
      "string"
    ],
    "cons": [
      "string"
    ],
    "overall_sentiment": "string"
  },
  "badges": [
    "string"
  ],
  "description": {
    "headline": "string",
    "bullet_descriptions": [
      "string"
    ],
    "soft_bullets": [
      "string"
    ],
    "downstream_description": "string",
    "downstream_description_html": "string"
  },
  "specifications": {},
  "wellness_attributes": [
    {
      "name": "string",
      "description": "string",
      "badge_url": "https://example.com/..."
    }
  ],
  "images": {
    "primary_image": "string",
    "alternate_images": [
      "string"
    ],
    "all_images": [
      "string"
    ]
  },
  "videos": [
    {
      "video_title": "string",
      "video_url": "https://example.com/...",
      "thumbnail_url": "https://example.com/...",
      "duration": "string",
      "mime_type": "string",
      "captions": [
        "string"
      ]
    }
  ],
  "variants": {
    "children_count": 0,
    "children": [
      {
        "tcin": "string",
        "title": "string",
        "dpci": "string",
        "upc": "string",
        "variation_name": "string",
        "variation_value": "string",
        "formatted_price": "string",
        "current_retail": 0.0,
        "reg_retail": 0.0,
        "primary_image": "string",
        "buy_url": "https://example.com/..."
      }
    ],
    "variation_hierarchy": [
      "string"
    ]
  },
  "protection_plans": [
    {
      "tcin": "string",
      "title": "string",
      "price": "string",
      "bullets": [
        "string"
      ]
    }
  ],
  "promotions": [
    {
      "promotion_id": "1234567890",
      "description": "string",
      "promotion_class": "string",
      "channel": "string",
      "circle_offer": false
    }
  ],
  "shipping_and_returns": {
    "return_policy_message": "string",
    "return_policy_url": "https://example.com/...",
    "cart_add_on_threshold": 0.0,
    "handling": {}
  },
  "availability": {
    "in_stock": false,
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
  "query": "string",
  "total_results": 0,
  "returned_results": 0,
  "source": "string",
  "results": [
    {
      "tcin": "string",
      "title": "string",
      "brand": "string",
      "url": "https://example.com/...",
      "price": {
        "formatted_current_price": "string",
        "formatted_comparison_price": "string",
        "current_retail": 0.0,
        "reg_retail": 0.0,
        "price_type": "string",
        "currency": "USD",
        "on_sale": false
      },
      "rating": 0.0,
      "reviews_count": 0,
      "image": "string",
      "badges": [
        "string"
      ],
      "bullet_descriptions": [
        "string"
      ],
      "specifications": {},
      "dpci": "string",
      "upc": "string",
      "fulfillment": "string",
      "in_stock": false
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
