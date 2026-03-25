"""CRE Underwriting with Atlas"""
from openai import OpenAI

client = OpenAI(
    base_url="https://api.swarmandbee.ai/v2",
    api_key="sb_live_your_key",
)

deal = """
Property: 120,000 SF cold storage facility
Location: Dallas, TX
Asking price: $28M
Cap rate: 6.8%
NOI: $1.9M
Tenant: Single NNN, 12-year remaining
"""

response = client.chat.completions.create(
    model="atlas-9b",
    messages=[
        {"role": "system", "content": "You are Atlas, a CRE underwriting intelligence system."},
        {"role": "user", "content": f"Underwrite this deal:\n{deal}"}
    ],
    max_tokens=2048,
)

print(response.choices[0].message.content)
