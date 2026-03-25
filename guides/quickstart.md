# Quick Start

## 1. Create an account

Go to [app.swarmandbee.ai/signup.html](https://app.swarmandbee.ai/signup.html)

## 2. Get your API key

After signup, find your key on the [API Keys](https://app.swarmandbee.ai/keys.html) page.

## 3. Make your first call

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.swarmandbee.ai/v2",
    api_key="sb_live_your_key_here",
)

response = client.chat.completions.create(
    model="atlas-9b",
    messages=[{"role": "user", "content": "What is DSCR in commercial real estate?"}]
)

print(response.choices[0].message.content)
```

## 4. Explore

- [Models](https://app.swarmandbee.ai/models.html) — see available AI models
- [Datasets](https://app.swarmandbee.ai/datasets.html) — browse training data
- [Billing](https://app.swarmandbee.ai/billing.html) — manage subscriptions
