"""Calculadora de lucro líquido e ponto de equilíbrio para marketplaces brasileiros."""

from __future__ import annotations

CHANNEL_PRESETS = {
    "mercadolivre_premium": {"fee_pct": 17.0, "fee_fixed_brl": 6.0},
    "mercadolivre_classico": {"fee_pct": 12.0, "fee_fixed_brl": 6.0},
    "shopee": {"fee_pct": 20.0, "fee_fixed_brl": 4.0},
    "kiwify": {"fee_pct": 8.99, "fee_fixed_brl": 2.49},
    "hotmart": {"fee_pct": 9.9, "fee_fixed_brl": 2.49},
}


def compute_margin(
    price_brl: float,
    cost_brl: float,
    channel: str = "mercadolivre_premium",
    tax_pct: float = 6.0,
    shipping_brl: float = 0.0,
) -> dict[str, float | str]:
    """Calcula comissão, imposto, lucro líquido unitário, margem % e preço mínimo de equilíbrio."""
    if price_brl <= 0:
        raise ValueError("price_brl deve ser positivo.")
    preset = CHANNEL_PRESETS.get(channel, CHANNEL_PRESETS["mercadolivre_premium"])
    fee_pct = preset["fee_pct"]
    fee_fixed = preset["fee_fixed_brl"]
    fee_brl = price_brl * (fee_pct / 100.0) + fee_fixed
    tax_brl = price_brl * (tax_pct / 100.0)
    profit = round(price_brl - cost_brl - shipping_brl - fee_brl - tax_brl, 2)
    margin_pct = round((profit / price_brl) * 100.0, 2)
    denom = 1.0 - ((fee_pct + tax_pct) / 100.0)
    breakeven = round((cost_brl + shipping_brl + fee_fixed) / denom, 2) if denom > 0 else 0.0
    return {
        "channel": channel,
        "price_brl": round(price_brl, 2),
        "fee_brl": round(fee_brl, 2),
        "tax_brl": round(tax_brl, 2),
        "net_profit_brl": profit,
        "net_margin_pct": margin_pct,
        "breakeven_price_brl": breakeven,
    }
