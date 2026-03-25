# POST /v2/chat/completions

OpenAI-compatible chat completions endpoint. Drop-in replacement for any OpenAI SDK.

## Request

```bash
curl -X POST https://api.swarmandbee.ai/v2/chat/completions \
  -H "Authorization: Bearer sb_live_your_key" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "atlas-9b",
    "messages": [{"role": "user", "content": "What is DSCR?"}],
    "max_tokens": 2048,
    "temperature": 0.7
  }'
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| model | string | Yes | Model ID: `atlas-9b`, `resolve-27b` |
| messages | array | Yes | Array of `{role, content}` objects |
| max_tokens | integer | No | Max tokens to generate (default 2048) |
| temperature | float | No | 0-2, default 0.7 |

## Response

```json
{
  "id": "chatcmpl-abc123",
  "object": "chat.completion",
  "model": "atlas-9b",
  "choices": [{
    "index": 0,
    "message": {"role": "assistant", "content": "DSCR stands for..."},
    "finish_reason": "stop"
  }],
  "usage": {"prompt_tokens": 42, "completion_tokens": 186, "total_tokens": 228}
}
```

## Auth

Requires active subscription or trial for the requested model.
