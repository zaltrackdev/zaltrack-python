"""Call any path with request() and handle API errors."""

from zaltrack import JsonResponse, ZalTrackAPIError, ZalTrackClient

with ZalTrackClient() as client:  # reads ZALTRACK_API_KEY
    try:
        response = client.request("GET", "/account")
        if isinstance(response, JsonResponse):
            print(response.data)
    except ZalTrackAPIError as error:
        print(f"HTTP {error.status}: {error}")
