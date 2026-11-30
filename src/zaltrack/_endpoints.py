"""Generated from the ZalTrack OpenAPI document. Do not edit by hand."""

from __future__ import annotations

from .models import EndpointDefinition

ENDPOINTS: dict[str, EndpointDefinition] = {
    "check_product": EndpointDefinition(
        path="/products/{id}/check",
        methods=("POST",),
        response="json",
        required=("id",),
    ),
    "delete_product": EndpointDefinition(
        path="/products/{id}",
        methods=("DELETE",),
        response="json",
        required=("id",),
    ),
    "get_account": EndpointDefinition(
        path="/account",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "get_article_history": EndpointDefinition(
        path="/history",
        methods=("GET",),
        response="json",
        required=("article_id",),
    ),
    "get_product": EndpointDefinition(
        path="/products/{id}",
        methods=("GET",),
        response="json",
        required=("id",),
    ),
    "list_products": EndpointDefinition(
        path="/products",
        methods=("GET",),
        response="json",
        required=(),
    ),
    "search_zalando": EndpointDefinition(
        path="/search",
        methods=("GET",),
        response="json",
        required=("query",),
    ),
    "track_product": EndpointDefinition(
        path="/products",
        methods=("POST",),
        response="json",
        required=("product",),
    ),
    "update_product": EndpointDefinition(
        path="/products/{id}",
        methods=("PATCH",),
        response="json",
        required=("id",),
    ),
}
