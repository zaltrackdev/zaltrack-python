"""Call the featured endpoint and print the JSON result."""

import json
import os

from zaltrack import ZalTrackClient

with ZalTrackClient(os.environ["ZALTRACK_API_KEY"]) as client:
    response = client.search_zalando(query="nike trainers")
    print(json.dumps(response.data, indent=2))
