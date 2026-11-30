# Examples

```sh
pip install zaltrack
export ZALTRACK_API_KEY="YOUR_API_KEY"
python examples/json_response.py
```

- `json_response.py` — call the featured endpoint and print the JSON result.
- `async_client.py` — use `AsyncZalTrackClient`.
- `any_endpoint.py` — call any path with `request()` and handle API errors.
