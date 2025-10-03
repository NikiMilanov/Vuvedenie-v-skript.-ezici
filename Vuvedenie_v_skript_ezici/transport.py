n = int(input("Въведете брой километри: "))
period = input("Въведете период от деня (ден/нощ): ").strip().lower()
taxi_start = 0.70
taxi_day = 0.79
taxi_night = 0.90
bus = 0.09
train = 0.06
prices = []
if period == "ден":
    taxi_price = taxi_start + n * taxi_day
else:
    taxi_price = taxi_start + n * taxi_night
prices.append(taxi_price)
if n >= 20:
    bus_price = n * bus
    prices.append(bus_price)
if n >= 100:
    train_price = n * train
    prices.append(train_price)
min_price = min(prices)
print(f"Най-евтиният транспорт струва: {min_price:.2f} лв.")