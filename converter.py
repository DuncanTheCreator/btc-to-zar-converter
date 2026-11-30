print("=== KUMESHEN'S BTC TO ZAR CONVERTER ===")

# Live price from 30 Nov 2026 - update this when price changes
btc_price_usd = 59375
btc_price_zar = 1031780

btc = float(input("How much BTC do you have? Example 0.1: "))

usd_value = btc * btc_price_usd
zar_value = btc * btc_price_zar

print(f"\n{btc} BTC = ${usd_value:,.2f} USD")
print(f"{btc} BTC = R{zar_value:,.2f} ZAR")

if btc >= 0.1:
    print("\nYou are holding serious money!")
else:
    print("\nKeep stacking - every sat counts!")