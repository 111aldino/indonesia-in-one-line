#!/usr/bin/env python3
"""Indonesia in One Line entry writer (final)."""
import os

ENTRY = "Come hungry. In Palembang we crack open a steaming pempek kapal selam, drown it in dark cuko — and the stranger beside you slides over his last kerupuk. That's Indonesia."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
