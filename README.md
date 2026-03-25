# Swarm & Bee — Documentation

> Infrastructure for the edge AI economy.
> Commercial Compute Intelligence Refinery (CCIR)

**Live docs:** https://app.swarmandbee.ai/docs.html
**API Base:** https://api.swarmandbee.ai

## Structure

```
docs/
├── api/                    # API reference
│   ├── authentication.md   # API keys, auth headers
│   ├── chat-completions.md # POST /v2/chat/completions
│   ├── models.md           # GET /v2/models + model details
│   ├── account.md          # GET /v2/account
│   ├── health.md           # GET /v2/health
│   ├── trial-signup.md     # POST /v2/trial/signup
│   ├── checkout.md         # POST /v2/checkout (Stripe)
│   ├── errors.md           # Error codes + handling
│   └── rate-limits.md      # Rate limits per tier
├── models/                 # Model documentation
│   ├── atlas.md            # Atlas — CRE underwriting
│   ├── resolve.md          # Resolve — credit & legal
│   ├── capital.md          # Capital — grants & funding
│   └── buddy.md            # SwarmBuddy — routing
├── datasets/               # Dataset documentation
│   ├── overview.md         # What Honey is, 8-stage pipeline
│   ├── domains.md          # All 10+ domains
│   ├── preview-api.md      # GET /v2/data/preview
│   ├── sample-api.md       # GET /api/data/sample
│   ├── schema.md           # JSONL formats per domain
│   └── quality.md          # JellyScore, tiers, CCIR
├── edge/                   # Edge device docs
│   ├── overview.md         # SwarmEdge product line
│   ├── edge-lite.md        # Orin Nano setup
│   ├── edge-pro.md         # AGX Orin setup
│   ├── edge-thor.md        # Thor setup
│   └── identity.md         # swarmedge.eth + DNS
├── identity/               # Identity & provenance
│   ├── ens.md              # swarmedge.eth subnames
│   ├── hedera.md           # On-chain provenance
│   └── ccir.md             # CCIR certification
├── guides/                 # Getting started guides
│   ├── quickstart.md       # Sign up → first API call
│   ├── python.md           # Python integration
│   ├── javascript.md       # JavaScript integration
│   ├── curl.md             # cURL examples
│   └── openai-sdk.md       # Using OpenAI SDK
├── examples/               # Code examples
│   ├── cre-underwriting.py
│   ├── credit-analysis.py
│   ├── dataset-download.py
│   └── streaming.py
└── .gitignore
```

## Quick Start

```bash
# 1. Get your API key at app.swarmandbee.ai
# 2. Install the OpenAI SDK
pip install openai

# 3. Make your first call
python -c "
from openai import OpenAI
client = OpenAI(base_url='https://api.swarmandbee.ai/v2', api_key='sb_live_your_key')
r = client.chat.completions.create(model='atlas-9b', messages=[{'role':'user','content':'What is DSCR?'}])
print(r.choices[0].message.content)
"
```

## Products

| Product | Price | Docs |
|---------|-------|------|
| Atlas | $199/mo | [models/atlas.md](models/atlas.md) |
| Resolve | $99/mo | [models/resolve.md](models/resolve.md) |
| Capital | $299/mo | [models/capital.md](models/capital.md) |
| Honey Datasets | $99/mo | [datasets/overview.md](datasets/overview.md) |
| Edge Lite | $995 | [edge/edge-lite.md](edge/edge-lite.md) |
| Edge Pro | $3,995 | [edge/edge-pro.md](edge/edge-pro.md) |
| Edge Thor | $7,995 | [edge/edge-thor.md](edge/edge-thor.md) |

## Links

- **Platform:** https://app.swarmandbee.ai
- **Marketing:** https://swarmandbee.ai
- **API:** https://api.swarmandbee.ai
- **GitHub:** https://github.com/SudoSuOps
- **Discord:** https://discord.gg/3MsKdPJE8V
