items = [
    {"name": "Железные Перчатки", "power": 12},
    {"name": "Топор Берсерка", "power": 64},
    {"name": "Два Джагера", "power": 38},
]

strong = list(filter(lambda item: item["power"] > 20, items))



boosted_powers = list(map(lambda item: item["power"], strong))

print("Strong items:", strong)
print("Boosted powers:", boosted_powers)