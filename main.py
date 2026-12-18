# Cold brew concentrate: ratio precision first, secret last.
# 100g coarse, 800g water, 1:8, steep 16h, dilute 1:1.
# Never squeeze grounds: bitterness stays trapped in the filter.
# Dilute 1:1 over ice keeps flavor balanced, never watery.
import os
TEXT = "100g coarse coffee + 800g cold water (1:8) in jar, stir once, steep 16h room temp, filter, dilute 1:1 over ice. Secret: never squeeze grounds—bitterness stays trapped."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(TEXT)
