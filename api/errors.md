# Error Codes

| Code | Meaning | Action |
|------|---------|--------|
| 400 | Bad Request | Check parameters |
| 401 | Unauthorized | Invalid or missing API key |
| 403 | Forbidden | No subscription or trial expired |
| 429 | Rate Limited | Slow down, check X-RateLimit headers |
| 502 | Model Unavailable | Model temporarily offline, retry |

## Error Response Format

```json
{"error": "No active subscription or trial. Visit swarmandbee.ai/pricing"}
```
