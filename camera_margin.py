#!/usr/bin/env python3
"""Quick break-even bid calculator for importing vintage cameras from Japan."""
import argparse

def max_bid_jpy(resale_usd: float, target_profit_usd: float, fx: float = 152.0, fee_pct: float = 13.0, intl_ship_usd: float = 34.0, jp_fee_jpy: float = 1800.0) -> int:
    net_proceeds = resale_usd * (1.0 - fee_pct / 100.0)
    avail_usd = net_proceeds - target_profit_usd - intl_ship_usd
    return max(0, int(avail_usd * fx - jp_fee_jpy))

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--resale-usd", type=float, default=420.0)
    p.add_argument("--profit-usd", type=float, default=80.0)
    p.add_argument("--fx", type=float, default=152.0)
    a = p.parse_args()
    print(f"Max safe bid: ¥{max_bid_jpy(a.resale_usd, a.profit_usd, fx=a.fx):,}")
