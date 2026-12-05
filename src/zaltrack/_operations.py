"""Generated from the ZalTrack OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from typing import Any, Literal, cast

from ._serialization import JSON_NULL
from .models import APIResponse, JsonResponse, RequestOptions


class _SyncOperations:
    """Generated ZalTrack endpoint methods."""

    __slots__ = ()

    def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    def check_product(
        self,
        *,
        id: str,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Check the price now. Asks for a check right away (1 credit), at most once per 5 minutes; earlier calls return the product unchanged. A paused product has to be resumed first. The check runs in the background; with wait=true the answer waits for it. Read last_e…

        ``POST /products/{id}/check``

        Args:
            id: product_id returned when the product was added
            wait: Answer once the check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse, self._call("check_product", {"id": id, "wait": wait}, request_options)
        )

    def delete_product(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop tracking a product. Removes the product and its price history.

        ``DELETE /products/{id}``

        Args:
            id: product_id returned when the product was added
        """
        return cast(JsonResponse, self._call("delete_product", {"id": id}, request_options))

    def get_account(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Plan and remaining credits. Your plan, the credits left (monthly allowance and packs), how many products you track and the credits they use per month, the credits each alert email costs, the days of history you can read and, on the free plan, the API and MCP requests…

        ``GET /account``
        """
        return cast(JsonResponse, self._call("get_account", {}, request_options))

    def get_article_history(
        self,
        *,
        article_id: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Price history of any article reference. Every price ZalTrack read for an article reference on a marketplace over the period, whoever tracks it, oldest first, with the lowest, highest and average of those prices. A price the store gave in another currency than the marketplace's i…

        ``GET /history``

        Args:
            article_id: Zalando article reference (NI112N022-A11)
            marketplace: Zalando store, e.g. de for zalando.de
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse,
            self._call(
                "get_article_history",
                {"article_id": article_id, "marketplace": marketplace, "days": days},
                request_options,
            ),
        )

    def get_product(
        self,
        *,
        id: str,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product and its price history. The product's latest state and every price read of the period, oldest first. The history covers every read of this article reference on this marketplace, including those made before you added it, so a product added today can come with mont…

        ``GET /products/{id}``

        Args:
            id: product_id returned when the product was added
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse, self._call("get_product", {"id": id, "days": days}, request_options)
        )

    def list_products(
        self,
        *,
        article_id: str | None = None,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        filter: Literal["all", "drops", "target", "out_of_stock", "attention", "paused"]
        | str
        | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List tracked products. Your watchlist, newest first, with each product's latest state and its recent prices (trend). Filter with article_id (and marketplace) to know if a product is tracked, or with filter to get the same lists as the app's tabs.

        ``GET /products``

        Args:
            article_id: Only this article reference
            marketplace: Only this Zalando store
            filter: Only the products of one of the app's watchlist filters. all: Every tracked product (default). drops: Cheaper now than when the product was added. target: At or below its target price. out_of_stock:…
            page: Page number
            limit: Products per page
        """
        return cast(
            JsonResponse,
            self._call(
                "list_products",
                {
                    "article_id": article_id,
                    "marketplace": marketplace,
                    "filter": filter,
                    "page": page,
                    "limit": limit,
                },
                request_options,
            ),
        )

    def search_zalando(
        self,
        *,
        query: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Search Zalando. Zalando search results (sponsored included), to find the article reference of a product. Free, limited to 30 searches per hour.

        ``GET /search``

        Args:
            query: Keywords
            marketplace: Zalando store, e.g. de for zalando.de
        """
        return cast(
            JsonResponse,
            self._call(
                "search_zalando", {"query": query, "marketplace": marketplace}, request_options
            ),
        )

    def track_product(
        self,
        *,
        product: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Track a product. Adds an article reference or a Zalando link to your watchlist. A reference alone works only for an article ZalTrack already knows (a search result, or one added by its link before): otherwise send its link. The first check runs in the back…

        ``POST /products``

        Args:
            product: article reference (NI112N022-A11) or Zalando product link. A reference alone works only for an article ZalTrack already knows (a search result, or one added by its link before): otherwise send its li…
            marketplace: Zalando store, e.g. de for zalando.de. A product link sets it on its own.
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
            wait: Answer once the first check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            self._call(
                "track_product",
                {
                    "product": product,
                    "marketplace": marketplace,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "wait": wait,
                },
                request_options,
            ),
        )

    def update_product(
        self,
        *,
        id: str,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        alert_on_drop: bool | None = None,
        paused: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Change alerts and checks. Target price, drop alerts, check interval, or pause. Send only what changes. On the free plan, alerts (price drop, back in stock, target price) email for the first 5 products added among the active ones with an alert set; the others stay t…

        ``PATCH /products/{id}``

        Args:
            id: product_id returned when the product was added
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
            alert_on_drop: Email when the price drops or the product is back in stock (on the free plan, for the first 5 products with an alert)
            paused: Stop checking (and charging) for now; false resumes, unless our team paused it (paused_by_team)
        """
        return cast(
            JsonResponse,
            self._call(
                "update_product",
                {
                    "id": id,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "alert_on_drop": alert_on_drop,
                    "paused": paused,
                },
                request_options,
            ),
        )

    def clear_target_price(
        self, *, id: str, request_options: RequestOptions | None = None
    ) -> JsonResponse:
        """Remove the product's target price.

        ``PATCH /products/{id}`` with the body ``{"target_price": null}``. ``update_product(target_price=None)``
        cannot do it, because ``None`` values are never sent.

        Args:
            id: product_id returned when the product was added
        """
        return cast(
            JsonResponse,
            self._call("update_product", {"id": id, "target_price": JSON_NULL}, request_options),
        )


class _AsyncOperations:
    """Generated ZalTrack endpoint methods."""

    __slots__ = ()

    async def _call(
        self, name: str, params: dict[str, Any], options: RequestOptions | None
    ) -> APIResponse:
        raise NotImplementedError

    async def check_product(
        self,
        *,
        id: str,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Check the price now. Asks for a check right away (1 credit), at most once per 5 minutes; earlier calls return the product unchanged. A paused product has to be resumed first. The check runs in the background; with wait=true the answer waits for it. Read last_e…

        ``POST /products/{id}/check``

        Args:
            id: product_id returned when the product was added
            wait: Answer once the check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            await self._call("check_product", {"id": id, "wait": wait}, request_options),
        )

    async def delete_product(
        self,
        *,
        id: str,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Stop tracking a product. Removes the product and its price history.

        ``DELETE /products/{id}``

        Args:
            id: product_id returned when the product was added
        """
        return cast(JsonResponse, await self._call("delete_product", {"id": id}, request_options))

    async def get_account(
        self,
        *,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Plan and remaining credits. Your plan, the credits left (monthly allowance and packs), how many products you track and the credits they use per month, the credits each alert email costs, the days of history you can read and, on the free plan, the API and MCP requests…

        ``GET /account``
        """
        return cast(JsonResponse, await self._call("get_account", {}, request_options))

    async def get_article_history(
        self,
        *,
        article_id: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Price history of any article reference. Every price ZalTrack read for an article reference on a marketplace over the period, whoever tracks it, oldest first, with the lowest, highest and average of those prices. A price the store gave in another currency than the marketplace's i…

        ``GET /history``

        Args:
            article_id: Zalando article reference (NI112N022-A11)
            marketplace: Zalando store, e.g. de for zalando.de
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse,
            await self._call(
                "get_article_history",
                {"article_id": article_id, "marketplace": marketplace, "days": days},
                request_options,
            ),
        )

    async def get_product(
        self,
        *,
        id: str,
        days: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Get a product and its price history. The product's latest state and every price read of the period, oldest first. The history covers every read of this article reference on this marketplace, including those made before you added it, so a product added today can come with mont…

        ``GET /products/{id}``

        Args:
            id: product_id returned when the product was added
            days: History period in days. The free plan reads the last 30: history_days says which period was returned.
        """
        return cast(
            JsonResponse, await self._call("get_product", {"id": id, "days": days}, request_options)
        )

    async def list_products(
        self,
        *,
        article_id: str | None = None,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        filter: Literal["all", "drops", "target", "out_of_stock", "attention", "paused"]
        | str
        | None = None,
        page: int | None = None,
        limit: int | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """List tracked products. Your watchlist, newest first, with each product's latest state and its recent prices (trend). Filter with article_id (and marketplace) to know if a product is tracked, or with filter to get the same lists as the app's tabs.

        ``GET /products``

        Args:
            article_id: Only this article reference
            marketplace: Only this Zalando store
            filter: Only the products of one of the app's watchlist filters. all: Every tracked product (default). drops: Cheaper now than when the product was added. target: At or below its target price. out_of_stock:…
            page: Page number
            limit: Products per page
        """
        return cast(
            JsonResponse,
            await self._call(
                "list_products",
                {
                    "article_id": article_id,
                    "marketplace": marketplace,
                    "filter": filter,
                    "page": page,
                    "limit": limit,
                },
                request_options,
            ),
        )

    async def search_zalando(
        self,
        *,
        query: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Search Zalando. Zalando search results (sponsored included), to find the article reference of a product. Free, limited to 30 searches per hour.

        ``GET /search``

        Args:
            query: Keywords
            marketplace: Zalando store, e.g. de for zalando.de
        """
        return cast(
            JsonResponse,
            await self._call(
                "search_zalando", {"query": query, "marketplace": marketplace}, request_options
            ),
        )

    async def track_product(
        self,
        *,
        product: str,
        marketplace: Literal["de", "fr", "it", "es", "co.uk"] | str | None = None,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        wait: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Track a product. Adds an article reference or a Zalando link to your watchlist. A reference alone works only for an article ZalTrack already knows (a search result, or one added by its link before): otherwise send its link. The first check runs in the back…

        ``POST /products``

        Args:
            product: article reference (NI112N022-A11) or Zalando product link. A reference alone works only for an article ZalTrack already knows (a search result, or one added by its link before): otherwise send its li…
            marketplace: Zalando store, e.g. de for zalando.de. A product link sets it on its own.
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
            wait: Answer once the first check is done (up to 45 seconds)
        """
        return cast(
            JsonResponse,
            await self._call(
                "track_product",
                {
                    "product": product,
                    "marketplace": marketplace,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "wait": wait,
                },
                request_options,
            ),
        )

    async def update_product(
        self,
        *,
        id: str,
        target_price: int | float | None = None,
        interval_minutes: int | None = None,
        alert_on_drop: bool | None = None,
        paused: bool | None = None,
        request_options: RequestOptions | None = None,
    ) -> JsonResponse:
        """Change alerts and checks. Target price, drop alerts, check interval, or pause. Send only what changes. On the free plan, alerts (price drop, back in stock, target price) email for the first 5 products added among the active ones with an alert set; the others stay t…

        ``PATCH /products/{id}``

        Args:
            id: product_id returned when the product was added
            target_price: Email the owner when the price goes at or below this amount (on the free plan, for the first 5 products with an alert). null removes it.
            interval_minutes: Minutes between two checks (1440 = daily). Checks faster than daily need a plan or a credit pack: every 60 minutes with a pack or Starter, 30 with Pro, 5 with Business.
            alert_on_drop: Email when the price drops or the product is back in stock (on the free plan, for the first 5 products with an alert)
            paused: Stop checking (and charging) for now; false resumes, unless our team paused it (paused_by_team)
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_product",
                {
                    "id": id,
                    "target_price": target_price,
                    "interval_minutes": interval_minutes,
                    "alert_on_drop": alert_on_drop,
                    "paused": paused,
                },
                request_options,
            ),
        )

    async def clear_target_price(
        self, *, id: str, request_options: RequestOptions | None = None
    ) -> JsonResponse:
        """Remove the product's target price.

        ``PATCH /products/{id}`` with the body ``{"target_price": null}``. ``update_product(target_price=None)``
        cannot do it, because ``None`` values are never sent.

        Args:
            id: product_id returned when the product was added
        """
        return cast(
            JsonResponse,
            await self._call(
                "update_product", {"id": id, "target_price": JSON_NULL}, request_options
            ),
        )
