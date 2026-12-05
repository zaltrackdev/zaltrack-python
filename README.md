# ZalTrack Python SDK

The official Python SDK for the [ZalTrack](https://www.zaltrack.dev) Zalando price tracking API.

Track Zalando prices and products with a scheduled watchlist, price history and alerts.

The SDK exposes **9 typed methods**, one per documented endpoint, with blocking and `asyncio` clients built on [HTTPX](https://www.python-httpx.org/), plus a generic `request()`.

## Requirements

- Python 3.11 or newer

## Installation

```sh
pip install zaltrack
```

## Get your API key

[Sign up for ZalTrack](https://www.zaltrack.dev/signup) or sign in, then copy your API key from the [dashboard](https://www.zaltrack.dev/app). The client reads the `ZALTRACK_API_KEY` environment variable when no key is passed.

## Quick start

```python
import os

from zaltrack import ZalTrackClient

with ZalTrackClient(os.environ["ZALTRACK_API_KEY"]) as client:
    response = client.search_zalando(query="nike trainers")
    print(response.data)
```

Keyword arguments mirror the [API reference](https://www.zaltrack.dev/docs). Python keywords get a trailing underscore (`from_=`), and the wire name is used on the request.

## Async I/O

```python
import asyncio

from zaltrack import AsyncZalTrackClient


async def main() -> None:
    async with AsyncZalTrackClient() as client:
        response = await client.search_zalando(query="nike trainers")
        print(response.data)


asyncio.run(main())
```

## HTTP methods

Each method uses the HTTP verb of its endpoint. `GET` and `DELETE` send parameters in the query string; `POST` and `PATCH` send them as a JSON body, except `wait` on `/products/{id}/check`, which stays in the query string. `None` values are never sent, so `update_product(target_price=None)` leaves the target price as it is: `clear_target_price(id=...)` removes it (it sends `{"target_price": null}`).

```python
client.clear_target_price(id="p1")
```

`None` values are omitted, `False` and `0` are sent, and sequences repeat the parameter name.

## Any endpoint

```python
response = client.request("GET", "/account")
```

## Errors

```python
from zaltrack import ZalTrackAPIError

try:
    client.search_zalando(query="nike trainers")
except ZalTrackAPIError as error:
    print(error.status, error.error_code, error, error.response_body)
```

| Error | When |
| --- | --- |
| `ZalTrackConfigurationError` | Missing API key, invalid options, unsupported method, closed client. |
| `ZalTrackSerializationError` | A required parameter is missing or a value can't be sent. |
| `ZalTrackTransportError` | Network failure or timeout. |
| `ZalTrackAPIError` | Non-2xx status (`status`, `error_message`, `error_code`, `response_body`, `raw_response`). `error_code` is the API's `error.code`, such as `insufficient_credits` or `product_limit` (`None` when the body has none). |
| `ZalTrackResponseDecodingError` | A success response could not be decoded. |

All of them extend `ZalTrackError`.

## Retries

Requests are retried up to 3 times after a network error, a `408`, `500`, `502`, `503` or `504`. Other statuses, such as `400`, `401`, `402`, `404` or `429`, and client-side timeouts are not retried: the API's rate limits last until the hour (or the day) is over, and on the free plan every retry would count as a request. The delay starts at 1 second and grows 1.5× per retry (capped at 30 seconds); a `Retry-After` header wins.

```python
client = ZalTrackClient(max_retries=5, retry_delay=0.5)

# or for one request
client.search_zalando(query="nike trainers", request_options=RequestOptions(max_retries=0))
```

## Batch requests

`batch()` runs a function per item on 10 threads (`concurrency`) and returns one `BatchResult` per item, in input order. A failing item never stops the others. `AsyncZalTrackClient.batch()` does the same with `asyncio`.

```python
inputs = ["nike trainers", "rain jacket", "leather boots"]
results = client.batch(inputs, lambda query: client.search_zalando(query=query), concurrency=5)

for result in results:
    if result.ok:
        print(result.value.data)
    else:
        print(inputs[result.index], result.error)
```

| Constant | Default | Description |
| --- | --- | --- |
| `DEFAULT_CONCURRENCY` | `10` | Tasks run at the same time by batch |
| `DEFAULT_TIMEOUT` | `120.0` | Request timeout (seconds) |
| `MAX_RETRIES` | `3` | Retry attempts after a network error, a 408/5xx |
| `RETRY_BACKOFF_FACTOR` | `1.5` | Exponential backoff multiplier |
| `DEFAULT_RETRY_DELAY` | `1.0` | Delay before the first retry (seconds) |

## Timeouts and custom HTTPX clients

```python
import httpx

from zaltrack import ZalTrackClient, RequestOptions

client = ZalTrackClient(timeout=60)  # seconds, default 120, None disables
client.search_zalando(query="nike trainers", request_options=RequestOptions(timeout=30))

# Bring your own HTTPX client (proxies, limits, event hooks…). You keep ownership of it.
http_client = httpx.Client(proxy="http://localhost:8080")
client = ZalTrackClient(http_client=http_client)
```

## Endpoints

9 methods, generated from the [OpenAPI document](https://www.zaltrack.dev/openapi.json), plus `clear_target_price()`.

| Method | HTTP | Description |
| --- | --- | --- |
| `check_product()` | POST `/products/{id}/check` | Asks for a check right away (1 credit), at most once per 5 minutes; earlier calls return the product unchanged. A paused product has to be… |
| `clear_target_price()` | PATCH `/products/{id}` | Removes the target price: sends `{"target_price": null}`. |
| `delete_product()` | DELETE `/products/{id}` | Removes the product and its price history. |
| `get_account()` | GET `/account` | Your plan, the credits left (monthly allowance and packs), how many products you track and the credits they use per month, the credits each… |
| `get_article_history()` | GET `/history` | Every price ZalTrack read for an article reference on a marketplace over the period, whoever tracks it, oldest first, with the lowest, high… |
| `get_product()` | GET `/products/{id}` | The product's latest state and every price read of the period, oldest first. The history covers every read of this article reference on thi… |
| `list_products()` | GET `/products` | Your watchlist, newest first, with each product's latest state and its recent prices (trend). Filter with article_id (and marketplace) to k… |
| `search_zalando()` | GET `/search` | Zalando search results (sponsored included), to find the article reference of a product. Free, limited to 30 searches per hour. |
| `track_product()` | POST `/products` | Adds an article reference or a Zalando link to your watchlist. A reference alone works only for an article ZalTrack already knows (a search… |
| `update_product()` | PATCH `/products/{id}` | Target price, drop alerts, check interval, or pause. Send only what changes. On the free plan, alerts (price drop, back in stock, target pr… |

## All ZalTrack SDKs

| SDK | Package | Install |
| --- | --- | --- |
| Node.js | [`@zaltrack/sdk`](https://www.npmjs.com/package/@zaltrack/sdk) | `npm install @zaltrack/sdk` |
| Python | [`zaltrack`](https://pypi.org/project/zaltrack/) | `pip install zaltrack` |
| Go | [`zaltrack-go`](https://pkg.go.dev/github.com/zaltrackdev/zaltrack-go) | `go get github.com/zaltrackdev/zaltrack-go` |
| .NET | [`ZalTrack`](https://www.nuget.org/packages/ZalTrack) | `dotnet add package ZalTrack` |
| Ruby | [`zaltrack`](https://rubygems.org/gems/zaltrack) | `gem install zaltrack` |
| PHP | [`zaltrack/sdk`](https://packagist.org/packages/zaltrack/sdk) | `composer require zaltrack/sdk` |
| Java | [`zaltrack-java`](https://github.com/zaltrackdev/zaltrack-java) | build from source, see its README |
| CLI | [`@zaltrack/cli`](https://www.npmjs.com/package/@zaltrack/cli) | `npm install -g @zaltrack/cli` |
| MCP server | [`@zaltrack/mcp`](https://www.npmjs.com/package/@zaltrack/mcp) | `npx -y @zaltrack/mcp` |

## Trademarks

ZALANDO® is a registered trademark of Zalando SE. ZalTrack is not affiliated with, endorsed or sponsored by Zalando.

## License

MIT — see [LICENSE](LICENSE).
